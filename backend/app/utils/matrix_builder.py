import pandas as pd
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.rating import Rating


async def get_all_ratings_df(db: AsyncSession) -> pd.DataFrame:
    result = await db.execute(select(Rating.user_id, Rating.product_id, Rating.rating))
    rows = result.fetchall()
    if not rows:
        return pd.DataFrame(columns=["user_id", "product_id", "rating"])
    return pd.DataFrame(rows, columns=["user_id", "product_id", "rating"]).astype({"rating": float})


async def build_rating_matrix(
    db: AsyncSession,
) -> tuple[pd.DataFrame, dict[int, int], dict[int, int]]:
    df = await get_all_ratings_df(db)
    if df.empty:
        return pd.DataFrame(), {}, {}

    pivot = df.pivot_table(index="user_id", columns="product_id", values="rating")

    user_ids = list(pivot.index)
    product_ids = list(pivot.columns)
    user_id_map = {uid: i for i, uid in enumerate(user_ids)}
    product_id_map = {pid: i for i, pid in enumerate(product_ids)}

    return pivot, user_id_map, product_id_map
