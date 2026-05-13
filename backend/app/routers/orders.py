from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, delete
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies import get_current_user
from app.models.cart import CartItem
from app.models.order import Order, OrderItem
from app.models.rating import Rating
from app.models.user import User
from app.schemas.order import OrderOut, OrderItemOut
from app.schemas.product import ProductOut

router = APIRouter(prefix="/orders", tags=["orders"])


def _product_out(p) -> ProductOut:
    return ProductOut(
        id=p.id, name=p.name, description=p.description, price=float(p.price),
        brand=p.brand, category_id=p.category_id, category_name=None,
        tags=p.tags or [], image_url=p.image_url,
        avg_rating=float(p.avg_rating or 0), rating_count=p.rating_count or 0,
        is_active=p.is_active, created_at=p.created_at,
    )


def _order_out(order: Order) -> OrderOut:
    items = [
        OrderItemOut(
            id=i.id,
            product_id=i.product_id,
            quantity=i.quantity,
            price_at_purchase=float(i.price_at_purchase),
            product=_product_out(i.product) if i.product else None,
        )
        for i in order.items
    ]
    return OrderOut(
        id=order.id,
        status=order.status,
        total_amount=float(order.total_amount),
        created_at=order.created_at,
        items=items,
    )


@router.post("", response_model=OrderOut, status_code=201)
async def checkout(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(CartItem)
        .options(joinedload(CartItem.product))
        .where(CartItem.user_id == current_user.id)
    )
    cart_items = result.scalars().all()

    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total = sum(float(item.product.price) * item.quantity for item in cart_items)

    order = Order(user_id=current_user.id, status="completed", total_amount=round(total, 2))
    db.add(order)
    await db.flush()

    for item in cart_items:
        db.add(OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price_at_purchase=float(item.product.price),
        ))

    # Add implicit ratings (4.5) for purchased products not yet rated
    rated_result = await db.execute(
        select(Rating.product_id).where(Rating.user_id == current_user.id)
    )
    already_rated = set(rated_result.scalars().all())

    for item in cart_items:
        if item.product_id not in already_rated:
            db.add(Rating(user_id=current_user.id, product_id=item.product_id, rating=4.5))

    await db.execute(delete(CartItem).where(CartItem.user_id == current_user.id))
    await db.commit()

    # Reload order with items + products
    order_result = await db.execute(
        select(Order)
        .options(selectinload(Order.items).joinedload(OrderItem.product))
        .where(Order.id == order.id)
    )
    order = order_result.scalar_one()
    return _order_out(order)


@router.get("", response_model=list[OrderOut])
async def list_orders(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Order)
        .options(selectinload(Order.items).joinedload(OrderItem.product))
        .where(Order.user_id == current_user.id)
        .order_by(Order.created_at.desc())
    )
    orders = result.scalars().all()
    return [_order_out(o) for o in orders]


@router.get("/{order_id}", response_model=OrderOut)
async def get_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Order)
        .options(selectinload(Order.items).joinedload(OrderItem.product))
        .where(Order.id == order_id, Order.user_id == current_user.id)
    )
    order = result.scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return _order_out(order)
