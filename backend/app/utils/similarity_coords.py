import numpy as np
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from app.models.product import Product
from app.models.category import Category


async def compute_similarity_coords(db: AsyncSession) -> list[dict]:
    result = await db.execute(
        select(Product, Category.name.label("category_name"))
        .outerjoin(Category, Product.category_id == Category.id)
        .where(Product.is_active == True)
        .limit(500)
    )
    rows = result.fetchall()
    if not rows:
        return []

    products = []
    corpus = []
    for row in rows:
        p = row[0]
        cat_name = row[1] or ""
        text = f"{p.name} {p.description or ''} {p.brand or ''} {cat_name} {' '.join(p.tags or [])}"
        corpus.append(text)
        products.append({"id": p.id, "name": p.name, "category_id": p.category_id, "brand": p.brand})

    vectorizer = TfidfVectorizer(max_features=3000, stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(corpus)

    n_components = min(3, tfidf_matrix.shape[1] - 1, tfidf_matrix.shape[0] - 1)
    svd = TruncatedSVD(n_components=n_components, random_state=42)
    coords_3d = svd.fit_transform(tfidf_matrix)

    # Normalize to [-1, 1] for clean 3D rendering
    for i in range(coords_3d.shape[1]):
        col = coords_3d[:, i]
        col_range = col.max() - col.min()
        if col_range > 0:
            coords_3d[:, i] = 2 * (col - col.min()) / col_range - 1

    result_list = []
    for i, p in enumerate(products):
        result_list.append({
            "id": p["id"],
            "name": p["name"],
            "category_id": p["category_id"],
            "brand": p["brand"],
            "x": float(coords_3d[i, 0]) if coords_3d.shape[1] > 0 else 0.0,
            "y": float(coords_3d[i, 1]) if coords_3d.shape[1] > 1 else 0.0,
            "z": float(coords_3d[i, 2]) if coords_3d.shape[1] > 2 else 0.0,
        })
    return result_list
