-- ============================================================
-- Multi-User Seed for Collaborative Filtering
-- Run in Supabase SQL Editor AFTER seed_real_products.sql
-- Creates 6 synthetic users + diverse ratings so CF works
-- ============================================================

-- 1. Insert synthetic users (password = "Test1234!" bcrypt hash)
INSERT INTO users (email, hashed_password, display_name, is_active, onboarding_complete, budget_min, budget_max)
VALUES
  ('alice@demo.com',   '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMaFMBGSaWgT4lZPeJNhHXrO5W', 'Alice',   TRUE, TRUE, 50,   500),
  ('bob@demo.com',     '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMaFMBGSaWgT4lZPeJNhHXrO5W', 'Bob',     TRUE, TRUE, 100,  1000),
  ('carol@demo.com',   '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMaFMBGSaWgT4lZPeJNhHXrO5W', 'Carol',   TRUE, TRUE, 20,   200),
  ('dave@demo.com',    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMaFMBGSaWgT4lZPeJNhHXrO5W', 'Dave',    TRUE, TRUE, 200,  2000),
  ('eve@demo.com',     '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMaFMBGSaWgT4lZPeJNhHXrO5W', 'Eve',     TRUE, TRUE, 30,   300),
  ('frank@demo.com',   '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMaFMBGSaWgT4lZPeJNhHXrO5W', 'Frank',   TRUE, TRUE, 500,  5000)
ON CONFLICT (email) DO NOTHING;

-- ============================================================
-- 2. Ratings for Alice (user_id resolved by email) — loves Electronics & Books
-- ============================================================
DO $$
DECLARE
  alice_id INTEGER;
  bob_id INTEGER;
  carol_id INTEGER;
  dave_id INTEGER;
  eve_id INTEGER;
  frank_id INTEGER;
BEGIN
  SELECT id INTO alice_id FROM users WHERE email = 'alice@demo.com';
  SELECT id INTO bob_id   FROM users WHERE email = 'bob@demo.com';
  SELECT id INTO carol_id FROM users WHERE email = 'carol@demo.com';
  SELECT id INTO dave_id  FROM users WHERE email = 'dave@demo.com';
  SELECT id INTO eve_id   FROM users WHERE email = 'eve@demo.com';
  SELECT id INTO frank_id FROM users WHERE email = 'frank@demo.com';

  -- ── Alice: Electronics + Books enthusiast ──────────────────
  INSERT INTO ratings (user_id, product_id, rating) VALUES
    (alice_id, 1,  5), (alice_id, 2,  4), (alice_id, 3,  5), (alice_id, 4,  5),
    (alice_id, 5,  4), (alice_id, 6,  3), (alice_id, 7,  4), (alice_id, 8,  3),
    (alice_id, 9,  5), (alice_id, 10, 5), (alice_id, 11, 4), (alice_id, 12, 4),
    (alice_id, 13, 5), (alice_id, 14, 5), (alice_id, 15, 3), (alice_id, 16, 4),
    -- Books (ids 76–100)
    (alice_id, 76, 5), (alice_id, 77, 5), (alice_id, 78, 4), (alice_id, 79, 4),
    (alice_id, 80, 5), (alice_id, 81, 3), (alice_id, 82, 4), (alice_id, 83, 5),
    (alice_id, 84, 4), (alice_id, 85, 5), (alice_id, 86, 4), (alice_id, 87, 3),
    (alice_id, 88, 5), (alice_id, 89, 4), (alice_id, 90, 3), (alice_id, 91, 4),
    -- Home (ids 101–125)
    (alice_id, 101, 4), (alice_id, 102, 3), (alice_id, 103, 5), (alice_id, 104, 4),
    (alice_id, 105, 3), (alice_id, 106, 5), (alice_id, 107, 4), (alice_id, 108, 3)
  ON CONFLICT (user_id, product_id) DO NOTHING;

  -- ── Bob: Sports + Automotive enthusiast ────────────────────
  INSERT INTO ratings (user_id, product_id, rating) VALUES
    (bob_id, 126, 5), (bob_id, 127, 5), (bob_id, 128, 4), (bob_id, 129, 5),
    (bob_id, 130, 4), (bob_id, 131, 3), (bob_id, 132, 4), (bob_id, 133, 5),
    (bob_id, 134, 5), (bob_id, 135, 4), (bob_id, 136, 3), (bob_id, 137, 4),
    (bob_id, 138, 5), (bob_id, 139, 4), (bob_id, 140, 3), (bob_id, 141, 5),
    -- Automotive (ids 176–200)
    (bob_id, 176, 5), (bob_id, 177, 4), (bob_id, 178, 5), (bob_id, 179, 3),
    (bob_id, 180, 4), (bob_id, 181, 5), (bob_id, 182, 4), (bob_id, 183, 3),
    (bob_id, 184, 5), (bob_id, 185, 4), (bob_id, 186, 3), (bob_id, 187, 4),
    (bob_id, 188, 5), (bob_id, 189, 4), (bob_id, 190, 3), (bob_id, 191, 5),
    -- Electronics overlap
    (bob_id, 10, 5), (bob_id, 11, 4), (bob_id, 15, 3), (bob_id, 16, 4),
    (bob_id, 9,  4), (bob_id, 13, 5), (bob_id, 14, 4), (bob_id, 8,  3)
  ON CONFLICT (user_id, product_id) DO NOTHING;

  -- ── Carol: Beauty + Clothing enthusiast ────────────────────
  INSERT INTO ratings (user_id, product_id, rating) VALUES
    (carol_id, 51,  5), (carol_id, 52,  4), (carol_id, 53,  5), (carol_id, 54,  4),
    (carol_id, 55,  3), (carol_id, 56,  5), (carol_id, 57,  4), (carol_id, 58,  5),
    (carol_id, 59,  4), (carol_id, 60,  3), (carol_id, 61,  4), (carol_id, 62,  5),
    (carol_id, 63,  4), (carol_id, 64,  3), (carol_id, 65,  5), (carol_id, 66,  4),
    -- Beauty (ids 151–175)
    (carol_id, 151, 5), (carol_id, 152, 5), (carol_id, 153, 4), (carol_id, 154, 5),
    (carol_id, 155, 4), (carol_id, 156, 3), (carol_id, 157, 5), (carol_id, 158, 4),
    (carol_id, 159, 5), (carol_id, 160, 4), (carol_id, 161, 3), (carol_id, 162, 5),
    (carol_id, 163, 4), (carol_id, 164, 3), (carol_id, 165, 5), (carol_id, 166, 4),
    -- Books overlap
    (carol_id, 76, 4), (carol_id, 77, 3), (carol_id, 78, 5), (carol_id, 79, 4),
    (carol_id, 80, 3), (carol_id, 81, 4), (carol_id, 82, 5), (carol_id, 83, 3)
  ON CONFLICT (user_id, product_id) DO NOTHING;

  -- ── Dave: High-end Electronics + Home ──────────────────────
  INSERT INTO ratings (user_id, product_id, rating) VALUES
    (dave_id, 1,  5), (dave_id, 2,  5), (dave_id, 4,  5), (dave_id, 5,  4),
    (dave_id, 6,  5), (dave_id, 7,  5), (dave_id, 8,  4), (dave_id, 17, 5),
    (dave_id, 18, 4), (dave_id, 19, 5), (dave_id, 20, 4), (dave_id, 21, 3),
    (dave_id, 22, 4), (dave_id, 23, 5), (dave_id, 24, 4), (dave_id, 25, 5),
    -- Home (ids 101–125)
    (dave_id, 101, 5), (dave_id, 102, 5), (dave_id, 103, 4), (dave_id, 104, 5),
    (dave_id, 105, 4), (dave_id, 106, 3), (dave_id, 107, 5), (dave_id, 108, 4),
    (dave_id, 109, 5), (dave_id, 110, 4), (dave_id, 111, 3), (dave_id, 112, 5),
    (dave_id, 113, 4), (dave_id, 114, 3), (dave_id, 115, 5), (dave_id, 116, 4),
    -- Books
    (dave_id, 76, 5), (dave_id, 79, 4), (dave_id, 82, 3), (dave_id, 85, 5),
    (dave_id, 88, 4), (dave_id, 91, 3), (dave_id, 94, 4), (dave_id, 97, 5)
  ON CONFLICT (user_id, product_id) DO NOTHING;

  -- ── Eve: Toys + Clothing ────────────────────────────────────
  INSERT INTO ratings (user_id, product_id, rating) VALUES
    (eve_id, 51,  4), (eve_id, 52,  3), (eve_id, 53,  5), (eve_id, 54,  4),
    (eve_id, 55,  5), (eve_id, 56,  4), (eve_id, 57,  3), (eve_id, 58,  5),
    (eve_id, 59,  4), (eve_id, 60,  5), (eve_id, 61,  4), (eve_id, 62,  3),
    (eve_id, 63,  5), (eve_id, 64,  4), (eve_id, 65,  3), (eve_id, 66,  5),
    -- Toys (ids 151–175 if toys, else use what we have)
    (eve_id, 126, 5), (eve_id, 127, 4), (eve_id, 128, 3), (eve_id, 129, 5),
    (eve_id, 130, 4), (eve_id, 131, 5), (eve_id, 132, 3), (eve_id, 133, 4),
    (eve_id, 134, 5), (eve_id, 135, 4), (eve_id, 136, 3), (eve_id, 137, 5),
    (eve_id, 138, 4), (eve_id, 139, 3), (eve_id, 140, 5), (eve_id, 141, 4),
    -- Beauty overlap
    (eve_id, 151, 5), (eve_id, 152, 4), (eve_id, 153, 3), (eve_id, 154, 5),
    (eve_id, 155, 4), (eve_id, 156, 3), (eve_id, 157, 5), (eve_id, 158, 4)
  ON CONFLICT (user_id, product_id) DO NOTHING;

  -- ── Frank: Premium everything ──────────────────────────────
  INSERT INTO ratings (user_id, product_id, rating) VALUES
    (frank_id, 1,  5), (frank_id, 4,  5), (frank_id, 6,  5), (frank_id, 8,  4),
    (frank_id, 10, 5), (frank_id, 14, 5), (frank_id, 17, 4), (frank_id, 21, 5),
    (frank_id, 25, 4), (frank_id, 26, 5), (frank_id, 27, 4), (frank_id, 28, 5),
    (frank_id, 29, 4), (frank_id, 30, 5), (frank_id, 101, 5), (frank_id, 103, 5),
    (frank_id, 105, 4), (frank_id, 107, 5), (frank_id, 109, 4), (frank_id, 111, 5),
    (frank_id, 126, 4), (frank_id, 128, 5), (frank_id, 130, 4), (frank_id, 132, 5),
    (frank_id, 151, 5), (frank_id, 153, 4), (frank_id, 155, 5), (frank_id, 157, 4),
    (frank_id, 176, 5), (frank_id, 178, 4), (frank_id, 180, 5), (frank_id, 182, 4),
    (frank_id, 76,  5), (frank_id, 78,  4), (frank_id, 80,  5), (frank_id, 82,  4),
    (frank_id, 51,  5), (frank_id, 53,  4), (frank_id, 55,  5), (frank_id, 57,  4)
  ON CONFLICT (user_id, product_id) DO NOTHING;

END $$;

-- 3. Update product rating statistics from all ratings
UPDATE products p
SET
  avg_rating   = sub.avg_r,
  rating_count = sub.cnt
FROM (
  SELECT product_id, ROUND(AVG(rating)::numeric, 2) AS avg_r, COUNT(*) AS cnt
  FROM ratings
  GROUP BY product_id
) sub
WHERE p.id = sub.product_id;

SELECT 'Seeded ' || COUNT(*) || ' users' AS result FROM users WHERE email LIKE '%@demo.com';
SELECT 'Total ratings: ' || COUNT(*) AS result FROM ratings;
