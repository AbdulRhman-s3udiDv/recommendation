-- ============================================================
-- AIE425 Recommender System — Supabase Schema
-- Paste this entire file into Supabase SQL Editor and run it.
-- ============================================================

-- Extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- ============================================================
-- TABLES
-- ============================================================

CREATE TABLE categories (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(100) NOT NULL UNIQUE,
    slug        VARCHAR(100) NOT NULL UNIQUE,
    icon        VARCHAR(100)
);

CREATE TABLE products (
    id            SERIAL PRIMARY KEY,
    name          VARCHAR(255) NOT NULL,
    description   TEXT,
    price         NUMERIC(10, 2) NOT NULL,
    brand         VARCHAR(100),
    category_id   INTEGER REFERENCES categories(id) ON DELETE SET NULL,
    tags          TEXT[]          DEFAULT '{}',
    image_url     VARCHAR(500),
    avg_rating    NUMERIC(3, 2)   DEFAULT 0.0,
    rating_count  INTEGER         DEFAULT 0,
    is_active     BOOLEAN         DEFAULT TRUE,
    created_at    TIMESTAMPTZ     DEFAULT NOW()
);

CREATE TABLE users (
    id                   SERIAL PRIMARY KEY,
    email                VARCHAR(255) NOT NULL UNIQUE,
    hashed_password      VARCHAR(255) NOT NULL,
    display_name         VARCHAR(100),
    is_active            BOOLEAN     DEFAULT TRUE,
    onboarding_complete  BOOLEAN     DEFAULT FALSE,
    budget_min           NUMERIC(10, 2) DEFAULT 0,
    budget_max           NUMERIC(10, 2) DEFAULT 10000,
    created_at           TIMESTAMPTZ DEFAULT NOW(),
    updated_at           TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE user_preferred_categories (
    user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE CASCADE,
    PRIMARY KEY (user_id, category_id)
);

CREATE TABLE user_preferred_brands (
    user_id INTEGER     NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    brand   VARCHAR(100) NOT NULL,
    PRIMARY KEY (user_id, brand)
);

CREATE TABLE ratings (
    id          SERIAL PRIMARY KEY,
    user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    product_id  INTEGER NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    rating      NUMERIC(2, 1) NOT NULL CHECK (rating >= 1.0 AND rating <= 5.0),
    created_at  TIMESTAMPTZ DEFAULT NOW(),
    updated_at  TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE (user_id, product_id)
);

CREATE TABLE recommendation_logs (
    id               SERIAL PRIMARY KEY,
    user_id          INTEGER     NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    method           VARCHAR(50) NOT NULL,
    product_ids      INTEGER[]   DEFAULT '{}',
    response_time_ms INTEGER,
    fetched_at       TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================================
-- INDEXES
-- ============================================================

CREATE INDEX idx_products_category   ON products(category_id);
CREATE INDEX idx_products_brand      ON products(brand);
CREATE INDEX idx_products_price      ON products(price);
CREATE INDEX idx_products_active     ON products(is_active);
CREATE INDEX idx_products_tags       ON products USING GIN(tags);
CREATE INDEX idx_products_name_trgm  ON products USING GIN(name gin_trgm_ops);

CREATE INDEX idx_ratings_user        ON ratings(user_id);
CREATE INDEX idx_ratings_product     ON ratings(product_id);
CREATE INDEX idx_ratings_score       ON ratings(rating);

CREATE INDEX idx_reclogs_user        ON recommendation_logs(user_id);
CREATE INDEX idx_reclogs_method      ON recommendation_logs(method);

-- ============================================================
-- SEED DATA — Categories
-- ============================================================

INSERT INTO categories (name, slug, icon) VALUES
  ('Electronics',     'electronics',    'laptop'),
  ('Clothing',        'clothing',       'shirt'),
  ('Books',           'books',          'book'),
  ('Home & Kitchen',  'home-kitchen',   'home'),
  ('Sports',          'sports',         'activity'),
  ('Beauty',          'beauty',         'sparkles'),
  ('Toys',            'toys',           'gift'),
  ('Automotive',      'automotive',     'car')
ON CONFLICT DO NOTHING;

-- ============================================================
-- SEED DATA — Products (200 rows via generate_series)
-- ============================================================

INSERT INTO products (name, description, price, brand, category_id, tags, avg_rating, rating_count)
SELECT
  cat.name || ' Product ' || gs.n,
  'High quality ' || lower(cat.name) || ' product with excellent features and durability. Model ' || gs.n || '.',
  ROUND((RANDOM() * 1800 + 20)::NUMERIC, 2),
  (ARRAY['Samsung','Apple','Sony','Nike','Adidas','LG','Bosch','Philips','Canon','Dell',
          'HP','Lenovo','Asus','Zara','H&M'])[floor(RANDOM()*15+1)::INTEGER],
  cat.id,
  ARRAY[
    lower(cat.name),
    CASE WHEN RANDOM() > 0.5 THEN 'popular' ELSE 'new-arrival' END,
    CASE WHEN RANDOM() > 0.5 THEN 'bestseller' ELSE 'sale' END
  ],
  ROUND((RANDOM() * 3 + 2)::NUMERIC, 1),   -- avg_rating 2.0–5.0
  floor(RANDOM() * 500 + 10)::INTEGER
FROM
  generate_series(1, 25) AS gs(n)
  CROSS JOIN categories cat
ON CONFLICT DO NOTHING;

-- ============================================================
-- SEED DATA — Users (100 rows)
-- ============================================================

INSERT INTO users (email, hashed_password, display_name, onboarding_complete, budget_min, budget_max)
SELECT
  'user' || gs.n || '@demo.com',
  -- bcrypt hash of "Password123!" — pre-computed so seeding is fast
  '$2b$12$He4anH/0cfowJmyzuG7tzO5oo00xeSj1cZu021.P/Rq.kbX4r9MMm',
  'Demo User ' || gs.n,
  TRUE,
  ROUND((RANDOM() * 200)::NUMERIC, 2),
  ROUND((RANDOM() * 2000 + 500)::NUMERIC, 2)
FROM generate_series(1, 100) AS gs(n)
ON CONFLICT DO NOTHING;

-- ============================================================
-- SEED DATA — Ratings (≈1500 rows, at least 15 per user)
-- ============================================================

INSERT INTO ratings (user_id, product_id, rating)
SELECT DISTINCT ON (u.id, p.id)
  u.id,
  p.id,
  ROUND(LEAST(5.0, GREATEST(1.0,
    (RANDOM() * 2 + 2.5 + (RANDOM() - 0.5))
  ))::NUMERIC, 1)
FROM
  generate_series(1, 100) AS u(id)
  CROSS JOIN LATERAL (
    SELECT id FROM products
    ORDER BY RANDOM()
    LIMIT (15 + floor(RANDOM() * 20)::INTEGER)
  ) p
ON CONFLICT (user_id, product_id) DO NOTHING;

-- ============================================================
-- SEED DATA — User preferred categories (2–3 per user)
-- ============================================================

INSERT INTO user_preferred_categories (user_id, category_id)
SELECT DISTINCT u.id, c.id
FROM
  generate_series(1, 100) AS u(id)
  CROSS JOIN LATERAL (
    SELECT id FROM categories ORDER BY RANDOM() LIMIT 3
  ) c
ON CONFLICT DO NOTHING;

-- ============================================================
-- SEED DATA — User preferred brands (2 per user)
-- ============================================================

INSERT INTO user_preferred_brands (user_id, brand)
SELECT DISTINCT u.id, b.brand
FROM
  generate_series(1, 100) AS u(id)
  CROSS JOIN LATERAL (
    SELECT unnest(ARRAY['Samsung','Apple','Sony','Nike','Adidas','LG','Bosch','Philips',
                         'Canon','Dell','HP','Lenovo','Asus','Zara','H&M']) AS brand
    ORDER BY RANDOM()
    LIMIT 2
  ) b
ON CONFLICT DO NOTHING;

-- ============================================================
-- Cart & Orders tables  (run after the schema above)
-- ============================================================

CREATE TABLE IF NOT EXISTS cart_items (
    id          SERIAL PRIMARY KEY,
    user_id     INTEGER NOT NULL REFERENCES users(id)    ON DELETE CASCADE,
    product_id  INTEGER NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    quantity    INTEGER NOT NULL DEFAULT 1 CHECK (quantity > 0),
    added_at    TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE (user_id, product_id)
);

CREATE TABLE IF NOT EXISTS orders (
    id           SERIAL PRIMARY KEY,
    user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    status       VARCHAR(50) NOT NULL DEFAULT 'completed',
    total_amount NUMERIC(10, 2) NOT NULL DEFAULT 0,
    created_at   TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS order_items (
    id                SERIAL PRIMARY KEY,
    order_id          INTEGER NOT NULL REFERENCES orders(id)   ON DELETE CASCADE,
    product_id        INTEGER          REFERENCES products(id) ON DELETE SET NULL,
    quantity          INTEGER NOT NULL DEFAULT 1,
    price_at_purchase NUMERIC(10, 2) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_cart_user    ON cart_items(user_id);
CREATE INDEX IF NOT EXISTS idx_orders_user  ON orders(user_id);
CREATE INDEX IF NOT EXISTS idx_oitems_order ON order_items(order_id);
CREATE INDEX IF NOT EXISTS idx_oitems_prod  ON order_items(product_id);

-- Done. Verify with:
-- SELECT COUNT(*) FROM products;   -- should be 200
-- SELECT COUNT(*) FROM users;      -- should be 100
-- SELECT COUNT(*) FROM ratings;    -- should be ~1500+
-- SELECT COUNT(*) FROM cart_items; -- should be 0 initially
-- SELECT COUNT(*) FROM orders;     -- should be 0 initially
