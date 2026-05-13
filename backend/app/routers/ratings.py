from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, func, insert
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies import get_current_user, get_recommender_registry
from app.models.rating import Rating
from app.models.product import Product
from app.models.category import Category
from app.models.user import User
from app.schemas.rating import RatingIn, RatingOut
from app.schemas.product import ProductOut
from app.services.cache_service import invalidate_user_cache

router = APIRouter(prefix="/ratings", tags=["ratings"])


@router.post("/", response_model=RatingOut, status_code=201)
async def submit_rating(
    body: RatingIn,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    product_row = await db.execute(select(Product).where(Product.id == body.product_id))
    product = product_row.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    stmt = (
        pg_insert(Rating)
        .values(user_id=current_user.id, product_id=body.product_id, rating=body.rating)
        .on_conflict_do_update(
            index_elements=["user_id", "product_id"],
            set_={"rating": body.rating},
        )
        .returning(Rating)
    )
    result = await db.execute(stmt)
    rating = result.scalar_one()

    # Recompute product avg_rating
    avg_result = await db.execute(
        select(func.avg(Rating.rating), func.count(Rating.id))
        .where(Rating.product_id == body.product_id)
    )
    avg, count = avg_result.first()
    product.avg_rating = float(avg or 0)
    product.rating_count = int(count or 0)

    await db.commit()
    await invalidate_user_cache(current_user.id)

    # Mark collaborative models as stale so next request re-fits with new rating
    registry = get_recommender_registry()
    for name in ("user_based", "item_based", "svd", "ncf"):
        rec = registry.get(name)
        if rec is not None:
            rec._fitted = False

    cat_row = await db.execute(
        select(Category.name).where(Category.id == product.category_id)
    )
    cat_name = cat_row.scalar_one_or_none()

    p_out = ProductOut(
        id=product.id, name=product.name, description=product.description,
        price=float(product.price), brand=product.brand, category_id=product.category_id,
        category_name=cat_name, tags=product.tags or [], image_url=product.image_url,
        avg_rating=float(product.avg_rating), rating_count=product.rating_count,
        is_active=product.is_active, created_at=product.created_at,
    )
    return RatingOut(
        id=rating.id, user_id=rating.user_id, product_id=rating.product_id,
        rating=float(rating.rating), created_at=rating.created_at, product=p_out,
    )


@router.get("/", response_model=list[RatingOut])
async def get_my_ratings(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    rows = (
        await db.execute(
            select(Rating, Product, Category.name.label("cat_name"))
            .join(Product, Rating.product_id == Product.id)
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Rating.user_id == current_user.id)
            .order_by(Rating.created_at.desc())
        )
    ).fetchall()

    result = []
    for rating, product, cat_name in rows:
        p_out = ProductOut(
            id=product.id, name=product.name, description=product.description,
            price=float(product.price), brand=product.brand, category_id=product.category_id,
            category_name=cat_name, tags=product.tags or [], image_url=product.image_url,
            avg_rating=float(product.avg_rating or 0), rating_count=product.rating_count or 0,
            is_active=product.is_active, created_at=product.created_at,
        )
        result.append(RatingOut(
            id=rating.id, user_id=rating.user_id, product_id=rating.product_id,
            rating=float(rating.rating), created_at=rating.created_at, product=p_out,
        ))
    return result
