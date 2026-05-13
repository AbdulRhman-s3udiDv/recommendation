from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies import get_current_user
from app.models.user import User, UserPreferredCategory, UserPreferredBrand
from app.models.rating import Rating
from app.models.product import Product
from app.models.category import Category
from app.schemas.user import UserOut, UserUpdate, PreferenceIn
from app.schemas.rating import RatingOut
from app.schemas.product import ProductOut
from app.services.cache_service import invalidate_user_cache

router = APIRouter(prefix="/users", tags=["users"])


def _user_to_out(user: User) -> UserOut:
    return UserOut(
        id=user.id,
        email=user.email,
        display_name=user.display_name,
        is_active=user.is_active,
        onboarding_complete=user.onboarding_complete,
        budget_min=float(user.budget_min or 0),
        budget_max=float(user.budget_max or 10000),
        created_at=user.created_at,
        preferred_category_ids=[pc.category_id for pc in (user.preferred_categories or [])],
        preferred_brand_names=[pb.brand for pb in (user.preferred_brands or [])],
    )


@router.get("/me", response_model=UserOut)
async def get_me(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(User).where(User.id == current_user.id)
    )
    user = result.scalar_one()
    # Load preferences eagerly
    cat_result = await db.execute(
        select(UserPreferredCategory).where(UserPreferredCategory.user_id == user.id)
    )
    user.preferred_categories = cat_result.scalars().all()
    brand_result = await db.execute(
        select(UserPreferredBrand).where(UserPreferredBrand.user_id == user.id)
    )
    user.preferred_brands = brand_result.scalars().all()
    return _user_to_out(user)


@router.put("/me", response_model=UserOut)
async def update_me(
    body: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if body.display_name is not None:
        current_user.display_name = body.display_name
    await db.commit()
    await db.refresh(current_user)
    current_user.preferred_categories = []
    current_user.preferred_brands = []
    return _user_to_out(current_user)


@router.post("/me/preferences", response_model=UserOut)
async def set_preferences(
    body: PreferenceIn,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    current_user.budget_min = body.budget_min
    current_user.budget_max = body.budget_max
    current_user.onboarding_complete = True

    await db.execute(
        delete(UserPreferredCategory).where(UserPreferredCategory.user_id == current_user.id)
    )
    await db.execute(
        delete(UserPreferredBrand).where(UserPreferredBrand.user_id == current_user.id)
    )

    for cat_id in body.category_ids:
        db.add(UserPreferredCategory(user_id=current_user.id, category_id=cat_id))
    for brand in body.brand_names:
        db.add(UserPreferredBrand(user_id=current_user.id, brand=brand))

    await db.commit()
    await invalidate_user_cache(current_user.id)

    cat_result = await db.execute(
        select(UserPreferredCategory).where(UserPreferredCategory.user_id == current_user.id)
    )
    current_user.preferred_categories = cat_result.scalars().all()
    brand_result = await db.execute(
        select(UserPreferredBrand).where(UserPreferredBrand.user_id == current_user.id)
    )
    current_user.preferred_brands = brand_result.scalars().all()
    return _user_to_out(current_user)


@router.get("/me/ratings", response_model=list[RatingOut])
async def get_my_ratings(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Rating, Product, Category.name.label("cat_name"))
        .join(Product, Rating.product_id == Product.id)
        .outerjoin(Category, Product.category_id == Category.id)
        .where(Rating.user_id == current_user.id)
        .order_by(Rating.created_at.desc())
    )
    rows = result.fetchall()
    out = []
    for rating, product, cat_name in rows:
        p_out = ProductOut(
            id=product.id, name=product.name, description=product.description,
            price=float(product.price), brand=product.brand, category_id=product.category_id,
            category_name=cat_name, tags=product.tags or [], image_url=product.image_url,
            avg_rating=float(product.avg_rating or 0), rating_count=product.rating_count or 0,
            is_active=product.is_active, created_at=product.created_at,
        )
        out.append(RatingOut(
            id=rating.id, user_id=rating.user_id, product_id=rating.product_id,
            rating=float(rating.rating), created_at=rating.created_at, product=p_out,
        ))
    return out
