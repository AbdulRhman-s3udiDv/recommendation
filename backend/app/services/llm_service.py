from typing import AsyncGenerator
from groq import AsyncGroq
from app.config import settings

_client: AsyncGroq | None = None


def _get_client() -> AsyncGroq:
    global _client
    if _client is None:
        _client = AsyncGroq(api_key=settings.GROQ_API_KEY)
    return _client


_SYSTEM_PROMPT = (
    "You are an intelligent e-commerce recommendation assistant. "
    "Your role is to explain product recommendations in a friendly, concise, and helpful way. "
    "Focus on why the products match the user's tastes, not technical details. "
    "Keep explanations to 2-3 sentences per product, conversational and warm."
)


async def stream_recommendation_explanation(
    method: str,
    products: list[dict],
    user_ratings: list[dict],
) -> AsyncGenerator[str, None]:
    if not settings.GROQ_API_KEY:
        yield "AI explanation requires a GROQ_API_KEY in your .env file."
        return

    method_labels = {
        "user_based": "users with similar tastes",
        "item_based": "similarity to products you love",
        "svd": "matrix factorization of your preferences",
        "ncf": "deep learning analysis of your behavior",
        "tfidf": "content similarity to your favorites",
        "knowledge": "your stated preferences and budget",
        "hybrid": "a combination of all recommendation algorithms",
    }
    method_desc = method_labels.get(method, method)
    top_products = products[:3]
    product_names = ", ".join(p.get("name", "Unknown") for p in top_products)
    top_rated = sorted(user_ratings, key=lambda x: x.get("rating", 0), reverse=True)[:3]
    liked_names = ", ".join(r.get("product_name", "Unknown") for r in top_rated) if top_rated else "various items"

    user_message = (
        f"The user previously loved: {liked_names}. "
        f"Using {method_desc}, we're recommending: {product_names}. "
        f"Please explain in 2-3 warm sentences why these products are great choices for this user."
    )

    client = _get_client()
    stream = await client.chat.completions.create(
        model="llama-3.1-8b-instant",
        max_tokens=300,
        messages=[
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        stream=True,
    )
    async for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            yield content


async def generate_onboarding_summary(
    preferences: dict,
    products: list[dict],
) -> AsyncGenerator[str, None]:
    budget_min = preferences.get("budget_min", 0)
    budget_max = preferences.get("budget_max", 10000)
    categories = preferences.get("category_names", [])
    brands = preferences.get("brand_names", [])
    top_products = [p.get("name", "Unknown") for p in products[:5]]

    user_message = (
        f"A new user set up their profile: budget ${budget_min}-${budget_max}, "
        f"interested in {', '.join(categories) if categories else 'general products'}, "
        f"prefers brands: {', '.join(brands) if brands else 'any'}. "
        f"We're showing them: {', '.join(top_products)}. "
        f"Write a warm, enthusiastic 2-3 sentence welcome message explaining their personalized recommendations."
    )

    client = _get_client()
    stream = await client.chat.completions.create(
        model="llama-3.1-8b-instant",
        max_tokens=250,
        messages=[
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        stream=True,
    )
    async for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            yield content
