from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies import get_current_user, get_recommender_registry
from app.models.user import User, UserPreferredCategory, UserPreferredBrand
from app.models.category import Category
from app.schemas.user import UserOut, PreferenceIn
from app.schemas.recommendation import RecommendationBatch
from app.services.cache_service import invalidate_user_cache
from app.services.llm_service import generate_onboarding_summary

router = APIRouter(prefix="/onboarding", tags=["onboarding"])


@router.post("/preferences", response_model=UserOut)
async def set_onboarding_preferences(
    body: PreferenceIn,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    current_user.budget_min = body.budget_min
    current_user.budget_max = body.budget_max
    current_user.onboarding_complete = True

    await db.execute(delete(UserPreferredCategory).where(UserPreferredCategory.user_id == current_user.id))
    await db.execute(delete(UserPreferredBrand).where(UserPreferredBrand.user_id == current_user.id))

    for cat_id in body.category_ids:
        db.add(UserPreferredCategory(user_id=current_user.id, category_id=cat_id))
    for brand in body.brand_names:
        db.add(UserPreferredBrand(user_id=current_user.id, brand=brand))

    await db.commit()
    await invalidate_user_cache(current_user.id)

    # Build response directly from the submitted data to avoid lazy-load on async session
    return UserOut(
        id=current_user.id,
        email=current_user.email,
        display_name=current_user.display_name,
        is_active=current_user.is_active,
        onboarding_complete=True,
        budget_min=float(body.budget_min),
        budget_max=float(body.budget_max),
        created_at=current_user.created_at,
        preferred_category_ids=list(body.category_ids),
        preferred_brand_names=list(body.brand_names),
    )


@router.get("/recommendations", response_model=RecommendationBatch)
async def get_onboarding_recommendations(
    current_user: User = Depends(get_current_user),
    registry: dict = Depends(get_recommender_registry),
    db: AsyncSession = Depends(get_db),
):
    from app.routers.recommendations import _get_recs
    return await _get_recs("knowledge", current_user.id, 12, registry, db)


@router.get("/summary")
async def get_onboarding_summary(
    current_user: User = Depends(get_current_user),
    registry: dict = Depends(get_recommender_registry),
    db: AsyncSession = Depends(get_db),
):
    cat_result = await db.execute(
        select(Category.name)
        .join(UserPreferredCategory, Category.id == UserPreferredCategory.category_id)
        .where(UserPreferredCategory.user_id == current_user.id)
    )
    category_names = [row[0] for row in cat_result.fetchall()]

    brand_result = await db.execute(
        select(UserPreferredBrand.brand).where(UserPreferredBrand.user_id == current_user.id)
    )
    brand_names = [row[0] for row in brand_result.fetchall()]

    from app.routers.recommendations import _get_recs
    batch = await _get_recs("knowledge", current_user.id, 5, registry, db)
    products = [{"name": item.product.name} for item in batch.items]

    preferences = {
        "budget_min": float(current_user.budget_min or 0),
        "budget_max": float(current_user.budget_max or 10000),
        "category_names": category_names,
        "brand_names": brand_names,
    }

    async def event_stream():
        async for chunk in generate_onboarding_summary(preferences, products):
            yield f"data: {chunk}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
