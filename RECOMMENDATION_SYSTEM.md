# Recommendation System — How It Works

This project implements **7 distinct recommendation algorithms** that run in parallel on every dashboard load. Each algorithm approaches the problem of "what should this user buy next?" from a different angle.

---

## Table of Contents

1. [User-Based Collaborative Filtering](#1-user-based-collaborative-filtering)
2. [Item-Based Collaborative Filtering](#2-item-based-collaborative-filtering)
3. [SVD Matrix Factorization](#3-svd-matrix-factorization)
4. [Neural Collaborative Filtering (NCF)](#4-neural-collaborative-filtering-ncf)
5. [Content-Based Filtering (TF-IDF)](#5-content-based-filtering-tf-idf)
6. [Knowledge-Based Filtering](#6-knowledge-based-filtering)
7. [Hybrid Weighted Ensemble](#7-hybrid-weighted-ensemble)
8. [System Architecture](#8-system-architecture)

---

## 1. User-Based Collaborative Filtering

**File:** `backend/app/recommenders/collaborative/user_based.py`

### Core Idea
*"Find users who rated products similarly to you, then recommend what they loved that you haven't tried."*

### How It Works

**Step 1 — Build the Rating Matrix**
All user ratings are loaded from the database and arranged into a matrix where each row is a user and each column is a product:

```
            iPhone  MacBook  PS5   Headphones ...
Alice          5       4     5         4
Bob            3       5     2         5
You            5       4     ?         ?
```

**Step 2 — Compute User Similarity**
Cosine similarity is calculated between every pair of user rows. Users with similar rating patterns get a score close to 1.0; dissimilar users get a score close to 0.

```
similarity(You, Alice) = 0.97   ← very similar taste
similarity(You, Bob)   = 0.31   ← different taste
```

**Step 3 — Find Neighbors**
The top 10 most similar users (excluding yourself) are selected as your "neighborhood."

**Step 4 — Score Candidate Products**
For every product a neighbor has rated ≥ 3.5 that you haven't rated, a weighted score is computed:

```
score(product) = Σ  similarity(neighbor) × neighbor_rating
```

**Step 5 — Return Top-K**
The products with the highest accumulated scores are returned, sorted descending.

### When It Fails / Fallback
If you are a new user not yet in the model, or if no neighbors have rated products you haven't seen, the algorithm re-fits with fresh data. If it still cannot generate candidates, it falls back to **top-rated products in your preferred categories**.

---

## 2. Item-Based Collaborative Filtering

**File:** `backend/app/recommenders/collaborative/item_based.py`

### Core Idea
*"Find products that are similar to products you already loved, based on how other users rated them together."*

### How It Works

**Step 1 — Build the Item-Item Similarity Matrix**
The same user-product rating matrix is transposed so each row is now a product. Cosine similarity is computed between every pair of product rows:

```
similarity(iPhone, MacBook)    = 0.88   ← often bought by same users
similarity(iPhone, Yoga Mat)   = 0.12   ← rarely co-rated
```

**Step 2 — Identify Your Liked Products**
Your rated products with a rating ≥ 3.5 are considered "liked."

**Step 3 — Score Unrated Products**
For each unrated product, the algorithm looks at how similar it is to your liked products and picks the highest similarity contribution:

```
score(product) = max over liked_products of (similarity × your_rating)
```

**Step 4 — Return Top-K**
Products are ranked by score. The reasoning shown to you includes the specific liked product that triggered each recommendation (e.g., *"Similar to 'Sony WH-1000XM5' which you rated 5/5"*).

### Key Difference from User-Based
User-based asks *"who is like me?"* while item-based asks *"what is like what I liked?"*. Item-based is generally more stable because item similarity changes slowly, whereas user tastes shift frequently.

### Fallback
If you have no highly-rated products (all ratings < 3.5), or if no unrated similar items exist, falls back to top-rated products in your preferred categories.

---

## 3. SVD Matrix Factorization

**File:** `backend/app/recommenders/collaborative/svd_recommender.py`

### Core Idea
*"Compress the entire user-product rating matrix into hidden factors (latent features) and use those to predict your rating for every product you haven't tried."*

### How It Works

**Step 1 — Build the Full Rating Matrix**
Same user-product matrix as before, but now it includes all users × all products (most entries are 0/missing).

**Step 2 — Apply Truncated SVD**
SVD (Singular Value Decomposition) decomposes the matrix into three smaller matrices:

```
R (users × products)  ≈  U × Σ × Vᵀ
```

- **U** — each user expressed as a vector of `n_factors` hidden features
- **Σ** — importance weights for each hidden feature
- **Vᵀ** — each product expressed as a vector of `n_factors` hidden features

The hidden factors might loosely correspond to concepts like *"premium electronics buyer"*, *"fitness enthusiast"*, *"book lover"* — but they are learned automatically with no human labels.

The project uses `n_factors = 50` by default.

**Step 3 — Reconstruct and Predict**
The matrix is reconstructed by multiplying U × Σ × Vᵀ back, filling in the missing ratings with predicted values:

```
predicted_rating(you, PS5) = reconstructed_matrix[your_row, ps5_col]
```

**Step 4 — Rank All Unrated Products**
Every active product you haven't rated gets a predicted score. Products with the highest predicted ratings are returned.

**Cold Start Handling**
If you are not in the training data, your predicted rating defaults to the global average (≈ the mean of all ratings in the system).

---

## 4. Neural Collaborative Filtering (NCF)

**File:** `backend/app/recommenders/collaborative/ncf_recommender.py`  
**Model:** `backend/app/ml/ncf_model.py`

### Core Idea
*"Replace the linear dot-product in classic CF with a deep neural network that can learn complex, non-linear patterns in user-product interactions."*

### How It Works

**Step 1 — Learn Embeddings**
Each user and each product is represented as a dense embedding vector (64 dimensions by default). These are randomly initialized and then trained.

```
User "You"   → [0.23, -0.81, 0.44, ...]   (64 numbers)
Product PS5  → [0.67,  0.12, -0.33, ...]  (64 numbers)
```

**Step 2 — Neural Network Architecture**
The user and product embeddings are concatenated and passed through fully-connected layers:

```
[user_embedding ∥ item_embedding]
        → Dense(128, ReLU)
        → Dense(64, ReLU)
        → Dense(32, ReLU)
        → Dense(1, Sigmoid) × 5   →  predicted_rating (1–5)
```

**Step 3 — Training**
The network is trained using Mean Squared Error loss on all existing (user, product, rating) triples. Training runs for 30 epochs with Adam optimizer, batch size 256.

**Step 4 — Inference**
For every unrated product, the trained network predicts your rating. The top-K products by predicted score are returned.

### Advantage Over SVD
SVD is a linear model — it can only capture additive combinations of latent factors. NCF can learn that *"a user who likes both gaming AND premium audio is especially likely to love the PlayStation 5 with a Sony headset"* — a non-linear interaction that SVD misses.

### Fallback
If the model is not trained yet (< 10 ratings in the system) or if you are not in the training data, falls back to top-rated products in your preferred categories.

---

## 5. Content-Based Filtering (TF-IDF)

**File:** `backend/app/recommenders/content_based/tfidf_recommender.py`

### Core Idea
*"Analyze the text content of products you've rated highly, build a profile of your taste in words, then find products with the most similar text profiles."*

### How It Works

**Step 1 — Build Product Text Corpus**
For every product, a text document is created by concatenating:

```
"{name} {description} {brand} {category} {tags}"

Example:
"Sony WH-1000XM5 Headphones Industry-leading noise cancelling 30-hour battery 
 Sony Electronics audio bestseller"
```

**Step 2 — TF-IDF Vectorization**
Each product document is converted into a sparse numeric vector using TF-IDF:

- **TF (Term Frequency):** how often a word appears in this product's document
- **IDF (Inverse Document Frequency):** how rare a word is across all products (rare words are more informative)

A vocabulary of up to 5,000 terms (unigrams and bigrams) is used.

```
Product vector dimensions: ["noise cancelling", "battery life", "apple", "gaming", ...]
```

**Step 3 — Build Your User Profile Vector**
Your rated products are retrieved. Their TF-IDF vectors are combined into a single weighted average, where each product's weight is proportional to your rating:

```
user_profile = Σ  (your_rating / 5.0) × product_tfidf_vector
```

High-rated products pull the profile toward their content features more strongly.

**Step 4 — Cosine Similarity Search**
Cosine similarity is computed between your profile vector and every unrated product's vector. Products most aligned with your reading profile are returned.

```
similarity(your_profile, product) = (your_profile · product) / (|your_profile| × |product|)
```

### Cold Start Handling
If you have no ratings, the algorithm falls back to top-rated products from your preferred categories (chosen during onboarding).

### Why Content-Based Is Unique
Unlike collaborative methods, this algorithm does **not need any other users**. It only needs product descriptions and your own history. It can recommend niche or brand-new products that no one else has rated yet.

---

## 6. Knowledge-Based Filtering

**File:** `backend/app/recommenders/knowledge_based/rule_engine.py`

### Core Idea
*"Ignore what other users do entirely. Use explicit rules based on your stated preferences: budget, preferred categories, and preferred brands."*

### How It Works

**Step 1 — Load Your Preference Profile**
Three pieces of information are retrieved from your onboarding data:

- Budget range (e.g., $50–$500)
- Preferred categories (e.g., Electronics, Books)
- Preferred brands (e.g., Apple, Sony)

**Step 2 — Score Every Product**
All active, unrated products are retrieved and each is scored by a weighted formula:

| Signal | Weight | Score |
|--------|--------|-------|
| Price within your budget range | 30% | 1.0 if in range, 0.3 if outside |
| Product in your preferred category | 35% | 1.0 if match, 0.2 if not |
| Product by your preferred brand | 20% | 1.0 if match, 0.3 if not |
| Product's average community rating | 15% | avg_rating / 5.0 |

```
final_score = 0.30 × budget_score
            + 0.35 × category_score
            + 0.20 × brand_score
            + 0.15 × rating_score
```

**Step 3 — Sort and Return**
Products are sorted by `final_score` descending. The top-K are returned with a human-readable reasoning string:

> *"Recommended because it fits your $50–$500 budget and is in your preferred Electronics category"*

### Why Knowledge-Based Is Unique
This algorithm:
- Works perfectly for **brand-new users** (no ratings needed, just onboarding preferences)
- Is fully **explainable** — every recommendation has a direct logical reason
- Never suffers from cold-start or sparsity problems
- Acts as the **backbone fallback** for all other algorithms

---

## 7. Hybrid Weighted Ensemble

**File:** `backend/app/recommenders/hybrid/weighted_hybrid.py`

### Core Idea
*"Combine the ranked lists from all 6 algorithms using weighted Borda count voting to produce a single, superior recommendation list."*

### How It Works

**Step 1 — Collect All Sub-Algorithm Results**
All 6 algorithms (user-based, item-based, SVD, NCF, TF-IDF, knowledge) are run sequentially, each producing a ranked list of recommended products with scores.

**Step 2 — Weighted Borda Count**
For each product from each algorithm's list, a weighted rank score is computed:

```
borda_contribution = weight × (1 / rank)
```

Where rank 1 = top pick, rank 2 = second pick, etc.

Default algorithm weights:

| Algorithm | Weight |
|-----------|--------|
| SVD | 20% |
| NCF | 20% |
| User-Based CF | 15% |
| Item-Based CF | 15% |
| TF-IDF | 15% |
| Knowledge-Based | 15% |

**Step 3 — Aggregate Scores**
A product that appears at rank 1 in SVD (0.20 × 1.0 = 0.20) and rank 2 in NCF (0.20 × 0.5 = 0.10) accumulates a total borda score of 0.30. Products that multiple algorithms agree on rise to the top.

**Step 4 — Normalize and Return**
All borda scores are normalized by the maximum score so results are in [0, 1]. Products are sorted by final normalized score.

### Why Hybrid Outperforms Any Single Algorithm

Each algorithm has blind spots:

| Algorithm | Blind Spot |
|-----------|-----------|
| User-Based | Fails with few users, popularity bias |
| Item-Based | Can't recommend truly new items |
| SVD | Linear only, cold-start for new users |
| NCF | Requires training, needs many ratings |
| TF-IDF | Ignores social signals, over-specializes |
| Knowledge | Ignores actual user behavior, too rigid |

By combining all six, the hybrid compensates for each algorithm's weakness with the strengths of the others.

---

## 8. System Architecture

### Request Flow

```
Frontend: GET /api/v1/recommendations/all?k=8
                         │
                         ▼
              get_all_recommendations()
                         │
           ┌─────────────┼──────────────┐
           │   Sequential for-loop      │
           │   (7 methods, one DB       │
           │    session shared safely)  │
           └─────────────┼──────────────┘
                         │
           For each method:
           1. Check Redis cache → return if hit
           2. Call recommender.recommend(user_id, k, db)
              └─ If model stale → re-fit first
              └─ If no candidates → fallback
           3. Cache result in Redis (TTL: 5 min)
           4. Log to recommendation_logs table
                         │
                         ▼
              AllRecommendations response
              { user_based: [...], item_based: [...], ... }
                         │
                         ▼
              Frontend remaps keys: user_based → user-based
              Renders 7 horizontal scroll rows
```

### Model Lifecycle

```
Server Start
    │
    ├─ asyncio.create_task(_fit_recommenders)
    │         ↓  (background, own DB session)
    │   Fits: user_based, item_based, svd, ncf, tfidf
    │   knowledge & hybrid need no fit
    │
User submits rating
    │
    ├─ ratings router: sets _fitted = False for CF models
    │   (forces re-fit on next recommendation request)
    │
    └─ invalidate_user_cache (clears Redis)

Next recommendation request
    │
    └─ CF models see _fitted = False → re-fit with fresh DB data
       Results now reflect the new rating
```

### Caching Strategy

| Layer | What Is Cached | TTL |
|-------|---------------|-----|
| Redis | Per-user recommendation batches | 5 minutes |
| Redis | Evaluation metrics | 6 hours |
| Redis | Similarity coordinates | 1 hour |
| In-memory | Fitted models (vectorizer, matrices, weights) | Until rating submitted |

Empty batches are **never cached** — if an algorithm produces 0 results, the next request will retry computing instead of returning the stale empty cache.

### Evaluation Metrics

The Analytics page computes offline evaluation for each algorithm using leave-one-out cross-validation:

| Metric | Description |
|--------|-------------|
| **RMSE** | Root Mean Squared Error — average prediction error vs actual ratings |
| **Precision@5** | Fraction of top-5 recommendations that are truly relevant |
| **Recall@5** | Fraction of relevant items found in top-5 recommendations |
| **F1@5** | Harmonic mean of Precision@5 and Recall@5 |
