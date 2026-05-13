import math
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies import get_current_user
from app.models.product import Product
from app.models.category import Category
from app.models.user import User
from app.schemas.product import ProductOut, PaginatedProducts
from app.services.cache_service import get_cached_coords, cache_coords
from app.utils.similarity_coords import compute_similarity_coords

router = APIRouter(prefix="/products", tags=["products"])


def _to_out(p: Product, cat_name: str | None) -> ProductOut:
    return ProductOut(
        id=p.id, name=p.name, description=p.description, price=float(p.price),
        brand=p.brand, category_id=p.category_id, category_name=cat_name,
        tags=p.tags or [], image_url=p.image_url, avg_rating=float(p.avg_rating or 0),
        rating_count=p.rating_count or 0, is_active=p.is_active, created_at=p.created_at,
    )


@router.get("/", response_model=PaginatedProducts)
async def list_products(
    category_id: int | None = Query(None),
    brand: str | None = Query(None),
    min_price: float | None = Query(None),
    max_price: float | None = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    query = (
        select(Product, Category.name.label("cat_name"))
        .outerjoin(Category, Product.category_id == Category.id)
        .where(Product.is_active == True)
    )
    if category_id is not None:
        query = query.where(Product.category_id == category_id)
    if brand:
        query = query.where(Product.brand.ilike(f"%{brand}%"))
    if min_price is not None:
        query = query.where(Product.price >= min_price)
    if max_price is not None:
        query = query.where(Product.price <= max_price)

    count_q = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_q)).scalar() or 0

    offset = (page - 1) * limit
    rows = (await db.execute(query.offset(offset).limit(limit).order_by(Product.avg_rating.desc()))).fetchall()

    return PaginatedProducts(
        items=[_to_out(r[0], r[1]) for r in rows],
        total=total,
        page=page,
        limit=limit,
        pages=math.ceil(total / limit) if total else 1,
    )


@router.get("/search", response_model=list[ProductOut])
async def search_products(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    rows = (
        await db.execute(
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.is_active == True)
            .where(Product.name.ilike(f"%{q}%") | Product.description.ilike(f"%{q}%"))
            .limit(limit)
        )
    ).fetchall()
    return [_to_out(r[0], r[1]) for r in rows]


@router.get("/similarity-coords")
async def get_similarity_coords(
    _: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    cached = await get_cached_coords()
    if cached:
        return cached
    coords = await compute_similarity_coords(db)
    await cache_coords(coords)
    return coords


@router.get("/{product_id}", response_model=ProductOut)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    row = (
        await db.execute(
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.id == product_id)
        )
    ).first()
    if not row:
        raise HTTPException(status_code=404, detail="Product not found")
    return _to_out(row[0], row[1])
