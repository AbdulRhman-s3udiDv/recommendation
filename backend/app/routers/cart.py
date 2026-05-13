from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, delete, text
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies import get_current_user, get_recommender_registry
from app.models.cart import CartItem
from app.models.product import Product
from app.models.user import User
from app.schemas.cart import CartOut, CartItemOut, AddToCartRequest, UpdateCartItemRequest
from app.schemas.product import ProductOut
from app.schemas.recommendation import RecommendationBatch, RecommendationItem

router = APIRouter(prefix="/cart", tags=["cart"])


def _product_out(p: Product) -> ProductOut:
    return ProductOut(
        id=p.id, name=p.name, description=p.description, price=float(p.price),
        brand=p.brand, category_id=p.category_id, category_name=None,
        tags=p.tags or [], image_url=p.image_url,
        avg_rating=float(p.avg_rating or 0), rating_count=p.rating_count or 0,
        is_active=p.is_active, created_at=p.created_at,
    )


def _build_cart_out(items: list[CartItem]) -> CartOut:
    cart_items = [
        CartItemOut(
            id=item.id,
            product_id=item.product_id,
            quantity=item.quantity,
            added_at=item.added_at,
            product=_product_out(item.product),
        )
        for item in items
    ]
    total = sum(float(i.product.price) * i.quantity for i in items)
    return CartOut(items=cart_items, total=round(total, 2), item_count=sum(i.quantity for i in items))


@router.get("", response_model=CartOut)
async def get_cart(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(CartItem).options(joinedload(CartItem.product)).where(CartItem.user_id == current_user.id)
    )
    items = result.scalars().all()
    return _build_cart_out(list(items))


@router.post("/items", response_model=CartOut)
async def add_to_cart(
    body: AddToCartRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    product = await db.get(Product, body.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    result = await db.execute(
        select(CartItem).where(
            CartItem.user_id == current_user.id,
            CartItem.product_id == body.product_id,
        )
    )
    existing = result.scalar_one_or_none()
    if existing:
        existing.quantity += body.quantity
    else:
        db.add(CartItem(user_id=current_user.id, product_id=body.product_id, quantity=body.quantity))

    await db.commit()

    result2 = await db.execute(select(CartItem).options(joinedload(CartItem.product)).where(CartItem.user_id == current_user.id))
    return _build_cart_out(list(result2.scalars().all()))


@router.patch("/items/{product_id}", response_model=CartOut)
async def update_cart_item(
    product_id: int,
    body: UpdateCartItemRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(CartItem).where(CartItem.user_id == current_user.id, CartItem.product_id == product_id)
    )
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Item not in cart")

    if body.quantity <= 0:
        await db.delete(item)
    else:
        item.quantity = body.quantity

    await db.commit()

    result2 = await db.execute(select(CartItem).options(joinedload(CartItem.product)).where(CartItem.user_id == current_user.id))
    return _build_cart_out(list(result2.scalars().all()))


@router.delete("/items/{product_id}", response_model=CartOut)
async def remove_cart_item(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await db.execute(
        delete(CartItem).where(CartItem.user_id == current_user.id, CartItem.product_id == product_id)
    )
    await db.commit()

    result = await db.execute(select(CartItem).options(joinedload(CartItem.product)).where(CartItem.user_id == current_user.id))
    return _build_cart_out(list(result.scalars().all()))


@router.delete("", response_model=CartOut)
async def clear_cart(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await db.execute(delete(CartItem).where(CartItem.user_id == current_user.id))
    await db.commit()
    return CartOut(items=[], total=0.0, item_count=0)


@router.get("/also-bought", response_model=RecommendationBatch)
async def also_bought(
    product_ids: str = "",
    current_user: User = Depends(get_current_user),
    registry: dict = Depends(get_recommender_registry),
    db: AsyncSession = Depends(get_db),
):
    if not product_ids:
        return RecommendationBatch(items=[], method="also-bought", total=0)

    ids = [int(x) for x in product_ids.split(",") if x.strip().isdigit()]
    if not ids:
        return RecommendationBatch(items=[], method="also-bought", total=0)

    # Find products frequently purchased together via order co-occurrence
    sql = text("""
        SELECT oi2.product_id, COUNT(*) AS score
        FROM order_items oi1
        JOIN order_items oi2 ON oi1.order_id = oi2.order_id
            AND oi2.product_id != oi1.product_id
        WHERE oi1.product_id = ANY(:ids)
          AND oi2.product_id != ALL(:ids)
        GROUP BY oi2.product_id
        ORDER BY score DESC
        LIMIT 8
    """)
    try:
        result = await db.execute(sql, {"ids": ids})
        rows = result.fetchall()
    except Exception:
        rows = []

    if rows:
        top_pids = [r[0] for r in rows]
        score_map = {r[0]: float(r[1]) for r in rows}
    else:
        # No order history yet — fall back to knowledge-based recs
        from app.routers.recommendations import _get_recs
        batch = await _get_recs("knowledge", current_user.id, 8, registry, db)
        # Filter out cart items
        filtered = [i for i in batch.items if i.product.id not in ids][:8]
        return RecommendationBatch(items=filtered, method="also-bought", total=len(filtered))

    products_result = await db.execute(select(Product).where(Product.id.in_(top_pids)))
    product_map = {p.id: p for p in products_result.scalars().all()}

    items = []
    max_score = max(score_map.values()) if score_map else 1.0
    for pid in top_pids:
        if pid not in product_map:
            continue
        p = product_map[pid]
        score = score_map[pid] / max_score
        items.append(RecommendationItem(
            product=_product_out(p),
            score=round(score, 4),
            reasoning="Customers who bought items in your cart also purchased this",
        ))

    return RecommendationBatch(items=items, method="also-bought", total=len(items))
