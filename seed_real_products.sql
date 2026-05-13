-- ============================================================
-- Real Products Seed  (200 items, 25 per category)
-- Run in Supabase SQL Editor
-- ============================================================

-- 1. Clear old generic data
DELETE FROM ratings;
DELETE FROM products;
ALTER SEQUENCE products_id_seq RESTART WITH 1;

-- 2. Insert real products
INSERT INTO products (name, description, price, brand, category_id, tags, avg_rating, rating_count, is_active) VALUES

-- ── Electronics (category_id = 1) ──────────────────────────────────────────
('Apple iPhone 15 Pro Max 256GB',      'Titanium design, A17 Pro chip, 48MP camera system.',                      1199.00, 'Apple',           1, ARRAY['electronics','smartphone','bestseller'],  4.8, 3420, TRUE),
('Samsung Galaxy S24 Ultra 512GB',     'Built-in S Pen, 200MP camera, Snapdragon 8 Gen 3.',                       1299.00, 'Samsung',         1, ARRAY['electronics','smartphone','flagship'],    4.7, 2810, TRUE),
('Sony WH-1000XM5 Headphones',         'Industry-leading noise cancelling, 30-hour battery.',                      349.99,  'Sony',            1, ARRAY['electronics','audio','bestseller'],       4.8, 5620, TRUE),
('Apple MacBook Pro 14" M3 Pro',       'M3 Pro chip, 18 GB unified memory, Liquid Retina XDR.',                   1999.00, 'Apple',           1, ARRAY['electronics','laptop','popular'],         4.9, 1870, TRUE),
('Dell XPS 15 Laptop',                 'Intel Core i7-13700H, OLED touch display, RTX 4070.',                     1799.00, 'Dell',            1, ARRAY['electronics','laptop','popular'],         4.6, 1230, TRUE),
('Sony Alpha A7 IV Mirrorless Camera', '33MP BSI sensor, 4K 60p video, real-time tracking.',                      2499.00, 'Sony',            1, ARRAY['electronics','camera','photography'],     4.8,  980, TRUE),
('Apple iPad Pro 12.9" M2',            'Liquid Retina XDR, ProRes video, Wi-Fi 6E.',                              1099.00, 'Apple',           1, ARRAY['electronics','tablet','popular'],         4.7, 2150, TRUE),
('Samsung 65" QLED 4K Smart TV',       'Neo QLED, Quantum Matrix Technology, 120Hz.',                             1497.00, 'Samsung',         1, ARRAY['electronics','tv','home'],                4.6, 3300, TRUE),
('Apple Watch Series 9 GPS 45mm',      'S9 chip, double tap gesture, blood oxygen app.',                           429.00,  'Apple',           1, ARRAY['electronics','wearable','bestseller'],    4.7, 4100, TRUE),
('Sony PlayStation 5 Console',         'Ultra-high speed SSD, DualSense controller, 4K gaming.',                  499.00,  'Sony',            1, ARRAY['electronics','gaming','popular'],         4.9, 8900, TRUE),
('Nintendo Switch OLED Model',         '7-inch OLED screen, enhanced audio, 64 GB storage.',                      349.99,  'Nintendo',        1, ARRAY['electronics','gaming','portable'],        4.8, 6700, TRUE),
('Bose QuietComfort 45 Headphones',    'Quiet and Aware modes, 24-hour battery, EQ adjust.',                       279.00,  'Bose',            1, ARRAY['electronics','audio','popular'],          4.6, 4200, TRUE),
('JBL Charge 5 Bluetooth Speaker',     '30-hour playtime, IP67 waterproof, built-in powerbank.',                   179.99,  'JBL',             1, ARRAY['electronics','audio','outdoor'],          4.7, 3800, TRUE),
('Apple AirPods Pro 2nd Gen',          'Active noise cancellation, Adaptive Transparency, H2 chip.',               249.00,  'Apple',           1, ARRAY['electronics','audio','bestseller'],       4.7, 7100, TRUE),
('GoPro HERO12 Black',                 '5.3K60 video, HyperSmooth 6.0, HDR photo.',                               399.99,  'GoPro',           1, ARRAY['electronics','camera','adventure'],       4.5, 2200, TRUE),
('Logitech MX Master 3S Mouse',        '8K DPI, quiet clicks, USB-C, MagSpeed scroll wheel.',                      99.99,   'Logitech',        1, ARRAY['electronics','accessories','popular'],    4.7, 5400, TRUE),
('Samsung Galaxy Tab S9+',             '12.4" AMOLED, Snapdragon 8 Gen 2, S Pen included.',                       999.00,  'Samsung',         1, ARRAY['electronics','tablet','popular'],         4.6, 1560, TRUE),
('LG OLED evo C3 55" TV',              'a9 Gen6 processor, Dolby Vision IQ, NVIDIA G-Sync.',                      1296.00, 'LG',              1, ARRAY['electronics','tv','premium'],             4.8, 2780, TRUE),
('Lenovo ThinkPad X1 Carbon Gen 11',   'Intel vPro, 14" IPS, under 1 kg, MIL-SPEC tested.',                      1549.00, 'Lenovo',          1, ARRAY['electronics','laptop','business'],        4.6,  870, TRUE),
('Canon EOS R6 Mark II',               '40fps continuous shooting, IBIS, 4K 60p video.',                          2499.00, 'Canon',           1, ARRAY['electronics','camera','professional'],    4.8,  760, TRUE),
('Razer BlackWidow V4 Keyboard',       'Razer Yellow linear switches, doubleshot keycaps, RGB.',                   139.99,  'Razer',           1, ARRAY['electronics','gaming','accessories'],     4.5, 1800, TRUE),
('Samsung Galaxy Watch 6 Classic 47mm','Rotating bezel, BioActive Sensor, sapphire crystal.',                      429.99,  'Samsung',         1, ARRAY['electronics','wearable','premium'],       4.5, 1340, TRUE),
('Anker PowerCore 26800 Power Bank',   '26800 mAh, dual USB-C 87W, charges MacBook in full.',                      79.99,   'Anker',           1, ARRAY['electronics','accessories','popular'],    4.6, 9200, TRUE),
('Asus ROG Zephyrus G14 2024',         'Ryzen 9 8945HS, RTX 4070, 165Hz OLED, 1.65 kg.',                         1799.00, 'Asus',            1, ARRAY['electronics','laptop','gaming'],          4.7,  990, TRUE),
('Amazon Echo Dot 5th Gen',            'Improved bass, room temperature sensor, Alexa built-in.',                   49.99,   'Amazon',          1, ARRAY['electronics','smart-home','popular'],     4.5,12300, TRUE),

-- ── Clothing (category_id = 2) ─────────────────────────────────────────────
('Levi''s 501 Original Fit Jeans',     'Classic 5-pocket straight-leg cut, button fly.',                            69.50,   'Levi''s',         2, ARRAY['clothing','jeans','bestseller'],          4.5, 8900, TRUE),
('Nike Air Force 1 ''07 Sneakers',     'Stitched overlays, pivot circle outsole, foam midsole.',                    90.00,   'Nike',            2, ARRAY['clothing','shoes','classic'],             4.7,15200, TRUE),
('Adidas Ultraboost 23 Running Shoes', 'Primeknit+ upper, BOOST midsole, Continental rubber outsole.',             189.99,  'Adidas',          2, ARRAY['clothing','shoes','running'],             4.6, 6800, TRUE),
('The North Face Nuptse Puffer Jacket','700-fill-power goose down, recycled materials, stowable.',                  279.00,  'The North Face',  2, ARRAY['clothing','jacket','winter'],             4.7, 3400, TRUE),
('Polo Ralph Lauren Classic Fit Polo', 'Soft cotton mesh, embroidered pony logo, ribbed collar.',                   89.50,   'Ralph Lauren',    2, ARRAY['clothing','polo','classic'],              4.6, 5600, TRUE),
('Calvin Klein Modern Cotton Hoodie',  'Fleece-lined, kangaroo pocket, CK logo print.',                             79.99,   'Calvin Klein',    2, ARRAY['clothing','hoodie','casual'],             4.4, 3100, TRUE),
('Tommy Hilfiger Straight Chino Pants','Stretch cotton, logo button, classic fit.',                                  69.99,   'Tommy Hilfiger',  2, ARRAY['clothing','pants','casual'],             4.3, 2400, TRUE),
('New Balance 990v6 Sneakers',         'ENCAP midsole, pigskin leather upper, Made in USA.',                       184.99,  'New Balance',     2, ARRAY['clothing','shoes','premium'],             4.7, 2800, TRUE),
('Uniqlo Ultra Light Down Jacket',     '800 fill-power, 3-way packing, water-repellent.',                           99.90,   'Uniqlo',          2, ARRAY['clothing','jacket','lightweight'],        4.6, 7200, TRUE),
('Champion Reverse Weave Sweatshirt',  'Reverse-weave construction, C logo, fleece lining.',                        59.99,   'Champion',        2, ARRAY['clothing','sweatshirt','casual'],         4.5, 4500, TRUE),
('Levi''s Sherpa Trucker Jacket',      'Sherpa lining, contrast stitching, button closure.',                       109.50,  'Levi''s',         2, ARRAY['clothing','jacket','popular'],            4.5, 3700, TRUE),
('Adidas Originals Trefoil T-Shirt',   '100% cotton, Trefoil graphic, regular fit.',                                30.00,   'Adidas',          2, ARRAY['clothing','t-shirt','casual'],            4.4, 6300, TRUE),
('Nike Dri-FIT Running Shorts 7"',     'Lightweight, mesh liner, zip pocket, UV protection.',                       35.00,   'Nike',            2, ARRAY['clothing','sports','running'],            4.5, 4100, TRUE),
('Patagonia R1 Fleece Pullover',       'Polartec Power Stretch, flatlock seams, zip neck.',                        149.00,  'Patagonia',       2, ARRAY['clothing','fleece','outdoor'],            4.7, 2600, TRUE),
('Converse Chuck Taylor All Star Hi',  'Canvas upper, medial eyelets, OrthoLite insole.',                           65.00,   'Converse',        2, ARRAY['clothing','shoes','classic'],             4.5, 9400, TRUE),
('Gap Classic Straight Jeans',         'Stretch denim, 5-pocket, regular fit.',                                     59.95,   'Gap',             2, ARRAY['clothing','jeans','popular'],             4.3, 3800, TRUE),
('Ray-Ban Aviator Classic Sunglasses', 'Polarized G-15 lens, 58mm frame, crystal gradient.',                       196.00,  'Ray-Ban',         2, ARRAY['clothing','accessories','premium'],       4.6, 5200, TRUE),
('Under Armour UA Tech 2.0 T-Shirt',   'Anti-odour tech, ultra-soft fabric, regular fit.',                          25.00,   'Under Armour',    2, ARRAY['clothing','sports','popular'],            4.4, 7800, TRUE),
('Columbia Watertight II Rain Jacket', 'Omni-Tech waterproof, packable, fully seam-sealed.',                        80.00,   'Columbia',        2, ARRAY['clothing','jacket','outdoor'],            4.5, 3600, TRUE),
('Vans Old Skool Skate Shoes',         'Waffle outsole, suede and canvas upper, padded collar.',                    70.00,   'Vans',            2, ARRAY['clothing','shoes','classic'],             4.6, 8700, TRUE),
('Lululemon Align Leggings 25"',       'Nulu fabric, four-way stretch, 25" inseam.',                                98.00,   'Lululemon',       2, ARRAY['clothing','sports','women'],              4.8,11200, TRUE),
('Brooks Ghost 15 Running Shoes',      'DNA LOFT v2 cushion, segmented crash pad, neutral.',                       139.95,  'Brooks',          2, ARRAY['clothing','shoes','running'],             4.7, 4300, TRUE),
('Dr. Martens 1460 Pascal Boots',      'Virginia leather, yellow welt stitch, air-cushioned sole.',                170.00,  'Dr. Martens',     2, ARRAY['clothing','boots','premium'],             4.6, 3200, TRUE),
('Hoka Clifton 9 Running Shoes',       'Meta-Rocker geometry, full EVA midsole, lightweight.',                     144.95,  'Hoka',            2, ARRAY['clothing','shoes','running'],             4.7, 3900, TRUE),
('Zara Oversized Wool Blend Coat',     '70% wool, drop shoulder, single-button closure.',                          129.00,  'Zara',            2, ARRAY['clothing','coat','winter'],               4.4, 1800, TRUE),

-- ── Books (category_id = 3) ────────────────────────────────────────────────
('Atomic Habits',                      'James Clear''s practical guide to building good habits.',                   16.99,   'Penguin',         3, ARRAY['books','self-help','bestseller'],         4.8,42000, TRUE),
('The 48 Laws of Power',               'Robert Greene''s laws distilled from history''s most powerful figures.',   21.00,   'Penguin',         3, ARRAY['books','self-help','popular'],            4.6,18500, TRUE),
('Thinking, Fast and Slow',            'Daniel Kahneman on the two systems that drive the way we think.',           17.00,   'Farrar',          3, ARRAY['books','psychology','popular'],           4.6,22300, TRUE),
('The Psychology of Money',            'Morgan Housel''s 19 short stories on wealth, greed, and happiness.',       14.99,   'Harriman',        3, ARRAY['books','finance','bestseller'],           4.7,31000, TRUE),
('Sapiens: A Brief History of Humankind','Yuval Noah Harari''s sweeping narrative of human history.',              16.99,   'Harper',          3, ARRAY['books','history','popular'],              4.6,35000, TRUE),
('Zero to One',                        'Peter Thiel''s notes on startups and how to build the future.',             14.00,   'Crown',           3, ARRAY['books','business','popular'],             4.5,19000, TRUE),
('Deep Work',                          'Cal Newport on rules for focused success in a distracted world.',           15.99,   'Grand Central',   3, ARRAY['books','productivity','popular'],         4.6,17800, TRUE),
('The Art of War',                     'Sun Tzu''s ancient treatise on military strategy and tactics.',              7.99,    'Penguin',         3, ARRAY['books','classic','strategy'],             4.5,28000, TRUE),
('Dune',                               'Frank Herbert''s epic science fiction novel about politics and ecology.',   18.99,   'Ace',             3, ARRAY['books','sci-fi','classic'],               4.8,26500, TRUE),
('The Lean Startup',                   'Eric Ries on how continuous innovation builds successful businesses.',       16.00,   'Crown',           3, ARRAY['books','business','startup'],             4.5,14200, TRUE),
('Can''t Hurt Me',                     'David Goggins on mastering your mind and defying the odds.',               18.00,   'Lioncrest',       3, ARRAY['books','motivation','bestseller'],        4.8,27600, TRUE),
('Rich Dad Poor Dad',                  'Robert Kiyosaki on what the rich teach their kids about money.',            12.99,   'Plata',           3, ARRAY['books','finance','classic'],              4.5,38000, TRUE),
('The Alchemist',                      'Paulo Coelho''s mystical story of Santiago, an Andalusian shepherd.',      12.00,   'HarperOne',       3, ARRAY['books','fiction','classic'],              4.7,45000, TRUE),
('Educated',                           'Tara Westover''s memoir of growing up in a survivalist family in Idaho.',  16.99,   'Random House',    3, ARRAY['books','memoir','popular'],               4.8,23000, TRUE),
('The Power of Now',                   'Eckhart Tolle''s guide to spiritual enlightenment through presence.',       14.39,   'New World',       3, ARRAY['books','spirituality','popular'],         4.6,20100, TRUE),
('Steve Jobs',                         'Walter Isaacson''s definitive biography of the Apple founder.',            17.99,   'Simon',           3, ARRAY['books','biography','popular'],            4.7,19400, TRUE),
('The 4-Hour Work Week',               'Timothy Ferriss on escaping the 9-5 and living anywhere.',                 16.99,   'Harmony',         3, ARRAY['books','lifestyle','popular'],            4.4,17200, TRUE),
('Principles: Life and Work',          'Ray Dalio''s fundamental truths and how to apply them.',                   21.99,   'Simon',           3, ARRAY['books','business','popular'],             4.6,12800, TRUE),
('Becoming',                           'Michelle Obama''s intimate memoir and years in the White House.',          16.99,   'Crown',           3, ARRAY['books','memoir','bestseller'],            4.9,31500, TRUE),
('1984',                               'George Orwell''s dystopian novel about surveillance and totalitarianism.',  9.99,    'Penguin',         3, ARRAY['books','fiction','classic'],              4.7,52000, TRUE),
('The Subtle Art of Not Giving a F*ck','Mark Manson on a counterintuitive approach to living a good life.',        14.99,   'Harper',          3, ARRAY['books','self-help','popular'],            4.5,28400, TRUE),
('How to Win Friends and Influence People','Dale Carnegie''s timeless guide to social success.',                   14.99,   'Simon',           3, ARRAY['books','self-help','classic'],            4.7,40000, TRUE),
('The Hitchhiker''s Guide to the Galaxy','Douglas Adams'' comedic science fiction omnibus.',                       14.99,   'Del Rey',         3, ARRAY['books','sci-fi','humor'],                 4.8,33000, TRUE),
('Meditations',                        'Marcus Aurelius'' private notes on Stoic philosophy.',                       8.99,    'Modern Library',  3, ARRAY['books','philosophy','classic'],           4.8,22000, TRUE),
('The Body Keeps the Score',           'Bessel van der Kolk on how trauma reshapes body and brain.',               18.99,   'Penguin',         3, ARRAY['books','psychology','popular'],           4.8,19800, TRUE),

-- ── Home & Kitchen (category_id = 4) ──────────────────────────────────────
('Instant Pot Duo 7-in-1 6Qt',         'Pressure cooker, slow cooker, rice cooker, steamer.',                       89.99,   'Instant Pot',     4, ARRAY['home','kitchen','bestseller'],            4.7,42000, TRUE),
('Dyson V15 Detect Cordless Vacuum',   'Laser dust detection, HEPA filtration, 60-min runtime.',                   699.99,  'Dyson',           4, ARRAY['home','cleaning','premium'],              4.7, 5400, TRUE),
('KitchenAid Artisan 5Qt Stand Mixer', '10 attachments, tilt-head design, 325W motor.',                            449.99,  'KitchenAid',      4, ARRAY['home','kitchen','popular'],               4.8,18000, TRUE),
('Nespresso Vertuo Next Coffee Machine','Centrifusion tech, 5 cup sizes, milk frother included.',                   179.00,  'Nespresso',       4, ARRAY['home','coffee','popular'],                4.5, 9800, TRUE),
('Le Creuset 5.5Qt Dutch Oven',        'Enameled cast iron, even heat distribution, oven safe.',                   419.95,  'Le Creuset',      4, ARRAY['home','cookware','premium'],              4.9, 6700, TRUE),
('Vitamix 5200 Blender',               'Variable speed, 64 oz container, 7-year warranty.',                        549.00,  'Vitamix',         4, ARRAY['home','kitchen','premium'],               4.7, 8200, TRUE),
('Ninja Foodi 9-in-1 Air Fryer 6.5Qt', 'Pressure cook, air fry, bake, broil, dehydrate.',                         199.99,  'Ninja',           4, ARRAY['home','kitchen','popular'],               4.5,12400, TRUE),
('Philips Hue White & Color Starter Kit','4 A19 bulbs, Bridge, 16 million colors, voice control.',                 199.99,  'Philips',         4, ARRAY['home','smart-home','popular'],            4.6, 7800, TRUE),
('iRobot Roomba j7+ Self-Emptying',    'iRobot OS, PrecisionVision, Clean Base, 60-day bin.',                      599.99,  'iRobot',          4, ARRAY['home','cleaning','smart'],                4.4, 4100, TRUE),
('Weber Spirit II E-310 Gas Grill',    '3 burners, 529 sq in cooking area, Flavorizer bars.',                      569.00,  'Weber',           4, ARRAY['home','outdoor','popular'],               4.7, 5600, TRUE),
('Breville Barista Express Espresso',  'Integrated conical burr grinder, 15 bars, steam wand.',                    699.95,  'Breville',        4, ARRAY['home','coffee','premium'],                4.7, 7100, TRUE),
('All-Clad D3 Stainless 10-Piece Set', 'Tri-ply construction, oven safe to 600°F, dishwasher safe.',               599.99,  'All-Clad',        4, ARRAY['home','cookware','premium'],              4.8, 3400, TRUE),
('Dyson Purifier Cool TP07',           'HEPA+Carbon filter, formaldehyde sensing, 350° oscillation.',              549.99,  'Dyson',           4, ARRAY['home','air-quality','premium'],           4.5, 2900, TRUE),
('Cuisinart 14-Cup Food Processor',    '720W motor, 4 stainless blades, dishwasher-safe parts.',                   199.99,  'Cuisinart',       4, ARRAY['home','kitchen','popular'],               4.5, 6300, TRUE),
('COSORI Air Fryer Max XL 5.8Qt',      '1700W, 11 presets, shake reminder, COSORI app.',                           119.99,  'COSORI',          4, ARRAY['home','kitchen','popular'],               4.6,21000, TRUE),
('Calphalon Classic Nonstick 10-Piece','Hard-anodized aluminum, 2-layer nonstick interior.',                       199.99,  'Calphalon',       4, ARRAY['home','cookware','popular'],              4.5, 5800, TRUE),
('OXO SoftWorks Mixing Bowl Set',      'Non-slip base, angled measurement markers, 3-piece.',                       34.99,   'OXO',             4, ARRAY['home','kitchen','popular'],               4.7, 9200, TRUE),
('Google Nest Learning Thermostat',    'Auto-schedule, remote control, energy history reports.',                    249.00,  'Google',          4, ARRAY['home','smart-home','popular'],            4.6,11000, TRUE),
('Brita Large 10-Cup Water Pitcher',   'BPA-free, reduces chlorine taste, filter indicator.',                       34.99,   'Brita',           4, ARRAY['home','kitchen','popular'],               4.5,15600, TRUE),
('Lodge 12" Cast Iron Skillet',        'Pre-seasoned, dual handles, US-made, oven safe.',                           44.90,   'Lodge',           4, ARRAY['home','cookware','classic'],              4.8,28000, TRUE),
('Keurig K-Elite Coffee Maker',        'Strong brew, iced coffee mode, 75 oz reservoir.',                          169.99,  'Keurig',          4, ARRAY['home','coffee','popular'],                4.4,12400, TRUE),
('Shark Navigator Lift-Away NV356E',   'HEPA filter, detachable canister, swivel steering.',                       149.99,  'Shark',           4, ARRAY['home','cleaning','popular'],              4.5,14800, TRUE),
('Zojirushi Stainless Mug 16oz',       'SlickSteel interior, 6h hot/12h cold, seamless lid.',                       34.99,   'Zojirushi',       4, ARRAY['home','kitchen','popular'],               4.8, 7600, TRUE),
('Waterpik Aquarius Water Flosser',    '10 pressure settings, 7 tips included, 90-sec timer.',                      79.99,   'Waterpik',        4, ARRAY['home','health','popular'],                4.5,17200, TRUE),
('Rubbermaid Brilliance Storage 22pc', 'Airtight lids, BPA-free, microwave safe, stack-friendly.',                  49.99,   'Rubbermaid',      4, ARRAY['home','kitchen','popular'],               4.6,13500, TRUE),

-- ── Sports (category_id = 5) ──────────────────────────────────────────────
('Peloton Bike+ Indoor Cycling Bike',  '24" rotating HD touchscreen, auto-resistance, 2 speakers.',               2495.00, 'Peloton',         5, ARRAY['sports','fitness','premium'],             4.7, 4300, TRUE),
('TRX GO Suspension Trainer System',   'Lightweight, 5 anchor options, 50+ exercise guide.',                       149.95,  'TRX',             5, ARRAY['sports','fitness','popular'],             4.6, 7800, TRUE),
('Bowflex SelectTech 552 Dumbbells',   'Adjusts from 5 to 52.5 lbs, 15 weight settings, space-saving.',           549.00,  'Bowflex',         5, ARRAY['sports','fitness','popular'],             4.7, 6500, TRUE),
('Garmin Forerunner 965 GPS Watch',    'AMOLED display, Training Readiness, triathlon mode.',                      599.99,  'Garmin',          5, ARRAY['sports','wearable','premium'],            4.7, 3100, TRUE),
('Nike Metcon 9 Training Shoes',       'Wide flat heel, Hyperlift insert, rubber outsole.',                        130.00,  'Nike',            5, ARRAY['sports','shoes','training'],              4.5, 4700, TRUE),
('Fitbit Charge 6 Fitness Tracker',    'Built-in GPS, ECG app, 7-day battery, Google integration.',               159.95,  'Fitbit',          5, ARRAY['sports','wearable','popular'],            4.4, 8200, TRUE),
('Hydro Flask 32oz Wide Mouth',        'TempShield double-wall, Flex Strap, dishwasher safe.',                      49.95,   'Hydro Flask',     5, ARRAY['sports','outdoor','popular'],             4.7,24000, TRUE),
('Manduka PRO Yoga Mat 6mm',           'Lifetime guarantee, non-slip, 71" x 24", 7 lbs.',                         120.00,  'Manduka',         5, ARRAY['sports','yoga','premium'],                4.7, 9400, TRUE),
('Polar H10 Heart Rate Sensor',        'Medical-grade ECG accuracy, Bluetooth + ANT+, 5kHz.',                       89.99,   'Polar',           5, ARRAY['sports','fitness','popular'],             4.6, 6200, TRUE),
('Callaway Rogue ST Max Driver',       'Jailbreak AI Speed Frame, Triaxial carbon crown, 460cc.',                  529.99,  'Callaway',        5, ARRAY['sports','golf','premium'],                4.6, 2100, TRUE),
('Wilson Clash 100 Pro v2 Tennis Racket','FreeFlex + StableSmart tech, 100 sq in, 11.2 oz.',                      229.99,  'Wilson',          5, ARRAY['sports','tennis','popular'],              4.6, 1800, TRUE),
('Lululemon Surge Short 6"',           'Swift fabric, liner with secure pouch, sweat-wicking.',                     68.00,   'Lululemon',       5, ARRAY['sports','clothing','popular'],            4.6, 5300, TRUE),
('Under Armour HOVR Phantom 3',        'UA HOVR cushioning, MapMyRun connected, molded heel.',                     140.00,  'Under Armour',    5, ARRAY['sports','shoes','running'],               4.5, 3600, TRUE),
('Yeti Roadie 24 Hard Cooler',         'Dry Ice compatible, T-Rex lid latches, 24 quart.',                         249.99,  'Yeti',            5, ARRAY['sports','outdoor','premium'],             4.7, 3800, TRUE),
('Theragun Prime Massage Gun',         'QuietForce, 5 attachments, 16mm amplitude, Bluetooth.',                    299.00,  'Theragun',        5, ARRAY['sports','recovery','popular'],            4.6, 7100, TRUE),
('TaylorMade Stealth 2 Iron Set 5-PW', 'Thru-Slot Speed Pocket, ECHO Damping, steel shaft.',                      899.99,  'TaylorMade',      5, ARRAY['sports','golf','premium'],                4.7, 1400, TRUE),
('Osprey Atmos AG 65 Backpack',        'Anti-Gravity suspension, mesh back panel, 65 liters.',                     320.00,  'Osprey',          5, ARRAY['sports','outdoor','premium'],             4.8, 2900, TRUE),
('SKLZ Agility Ladder 8-Rung',         'Adjustable 12" rungs, heavy-duty straps, carry bag.',                       29.99,   'SKLZ',            5, ARRAY['sports','training','popular'],            4.6, 8500, TRUE),
('Coleman Classic Propane Stove',      '20000 BTU, wind-baffled burners, adjustable valves.',                       59.99,   'Coleman',         5, ARRAY['sports','outdoor','camping'],             4.5,12700, TRUE),
('Nautilus R618 Recumbent Bike',       '25 resistance levels, 29 programs, media shelf, USB.',                     999.00,  'Nautilus',        5, ARRAY['sports','fitness','popular'],             4.4, 2200, TRUE),
('Rogue Ohio Power Bar',               '1500lb rating, 28.5mm shaft, zinc coated, dual knurl.',                    295.00,  'Rogue',           5, ARRAY['sports','strength','premium'],            4.9, 1900, TRUE),
('REI Co-op Trail Hut 4 Tent',         'Double-wall, freestanding, 2 doors + vestibules, 7.5 lbs.',               399.00,  'REI',             5, ARRAY['sports','camping','popular'],             4.6, 1600, TRUE),
('NordicTrack Commercial 1750 Treadmill','iFIT coach, 14" HD touchscreen, 22 mph, 40 workouts.',                  1999.00, 'NordicTrack',     5, ARRAY['sports','fitness','premium'],             4.5, 3400, TRUE),
('Titleist Pro V1 Golf Balls 12pk',    'High trajectory, drop-and-stop short game, ionomer casing.',               54.99,   'Titleist',        5, ARRAY['sports','golf','popular'],                4.8,14000, TRUE),
('Power Systems Battle Rope 1.5"x50ft','Poly Dacron, anchor strap included, HIIT workouts.',                       99.99,   'Power Systems',   5, ARRAY['sports','training','popular'],            4.6, 3800, TRUE),

-- ── Beauty (category_id = 6) ──────────────────────────────────────────────
('Dyson Airwrap Multi-Styler Complete','Coanda effect, 6 attachments, curl + smooth + dry.',                       599.99,  'Dyson',           6, ARRAY['beauty','hair','premium'],                4.6,12000, TRUE),
('La Mer Moisturizing Soft Cream 2oz', 'Miracle Broth, 24-hour hydration, firming effect.',                        390.00,  'La Mer',          6, ARRAY['beauty','skincare','luxury'],             4.6, 3200, TRUE),
('Charlotte Tilbury Magic Cream 50ml', '8 active skincare ingredients, brightening, SPF 15.',                      100.00,  'Charlotte Tilbury',6, ARRAY['beauty','skincare','popular'],           4.6, 5400, TRUE),
('NARS Soft Matte Complete Foundation','24-hour wear, SPF 10, 45 inclusive shades.',                                49.00,   'NARS',            6, ARRAY['beauty','makeup','popular'],              4.5, 7200, TRUE),
('Drunk Elephant C-Firma Fresh Serum', '15% L-ascorbic acid, ferulic acid, brightening.',                           90.00,   'Drunk Elephant',  6, ARRAY['beauty','skincare','popular'],            4.5, 8100, TRUE),
('Tatcha The Water Cream 50ml',        'Oil-free, Japanese botanicals, pore-refining moisturizer.',                 72.00,   'Tatcha',          6, ARRAY['beauty','skincare','luxury'],             4.7, 6800, TRUE),
('Sunday Riley Good Genes Lactic Acid','High potency, purified lactic acid, plumping serum.',                       85.00,   'Sunday Riley',    6, ARRAY['beauty','skincare','popular'],            4.5, 5900, TRUE),
('Olaplex No.3 Hair Perfector 250ml',  'At-home bond builder, reduces breakage, weekly treatment.',                 30.00,   'Olaplex',         6, ARRAY['beauty','hair','bestseller'],             4.7,19000, TRUE),
('Tom Ford Tobacco Vanille EDP 50ml',  'Oriental, tobacco, vanilla, cocoa — Private Blend.',                       280.00,  'Tom Ford',        6, ARRAY['beauty','fragrance','luxury'],            4.8, 4700, TRUE),
('Chanel No.5 Eau de Parfum 50ml',     'Floral aldehyde, jasmine, rose, sandalwood base.',                         150.00,  'Chanel',          6, ARRAY['beauty','fragrance','classic'],           4.7, 8900, TRUE),
('Giorgio Armani Si Passione EDP 50ml','Blackcurrant nectar, Freesia, rose, Cashmere Wood.',                       105.00,  'Armani',          6, ARRAY['beauty','fragrance','popular'],           4.6, 4200, TRUE),
('Urban Decay Naked 3 Palette',        '12 rose-hued neutrals, longwear, two full-size brushes.',                   54.00,   'Urban Decay',     6, ARRAY['beauty','makeup','popular'],              4.6,11200, TRUE),
('The Ordinary Retinol 1% in Squalane','High-strength retinol, squalane carrier, resurfacing.',                    11.90,   'The Ordinary',    6, ARRAY['beauty','skincare','popular'],            4.4,14000, TRUE),
('CeraVe Moisturizing Cream 19oz',     'MVE tech, ceramides, hyaluronic acid, fragrance-free.',                    19.97,   'CeraVe',          6, ARRAY['beauty','skincare','bestseller'],         4.8,42000, TRUE),
('Paula''s Choice 2% BHA Exfoliant',   'Salicylic acid, unclogs pores, reduces redness, 4oz.',                    34.00,   'Paula''s Choice', 6, ARRAY['beauty','skincare','popular'],            4.7,16000, TRUE),
('Bioderma Sensibio H2O 500ml',        'Micelle solution, removes makeup, soothes sensitive skin.',                 20.00,   'Bioderma',        6, ARRAY['beauty','skincare','popular'],            4.7,22000, TRUE),
('Maybelline Fit Me Matte Foundation', 'Oil-control, blurs pores, natural finish, 40 shades.',                      8.97,    'Maybelline',      6, ARRAY['beauty','makeup','popular'],              4.4,28000, TRUE),
('L''Oreal Elvive Extraordinary Oil',  '6 rare oils blend, shine serum, 3.4 fl oz bottle.',                       12.99,   'L''Oreal',        6, ARRAY['beauty','hair','popular'],                4.5,13000, TRUE),
('Neutrogena Rapid Wrinkle Repair',    'Retinol SA, glucose complex, hyaluronic acid, 1oz.',                       22.97,   'Neutrogena',      6, ARRAY['beauty','skincare','popular'],            4.4,18000, TRUE),
('Mario Badescu Facial Spray Rose',    'Aloe vera, herbs, rose water mist, refreshing 4oz.',                        9.00,    'Mario Badescu',   6, ARRAY['beauty','skincare','popular'],            4.6,24000, TRUE),
('e.l.f. Halo Glow Liquid Filter',     'Hyaluronic acid, squalane, buildable radiance, 8 shades.',                 14.00,   'e.l.f.',          6, ARRAY['beauty','makeup','popular'],              4.5,19000, TRUE),
('Foreo Luna 4 Face Cleansing Brush',  'T-Sonic pulsations, silicone, 300 uses per charge.',                       199.00,  'Foreo',           6, ARRAY['beauty','skincare','premium'],            4.5, 6700, TRUE),
('Estee Lauder Advanced Night Repair', '75 patents, strengthens barrier overnight, 1oz serum.',                    115.00,  'Estee Lauder',    6, ARRAY['beauty','skincare','luxury'],             4.7, 9800, TRUE),
('Nioxin System 2 Hair Care Kit',      'Scalp + hair treatment for natural hair thinning.',                         50.00,   'Nioxin',          6, ARRAY['beauty','hair','popular'],                4.4, 7200, TRUE),
('Revlon One-Step Hair Dryer & Brush', 'Oval brush, ionic tech, tourmaline ceramic coating.',                       59.99,   'Revlon',          6, ARRAY['beauty','hair','bestseller'],             4.5,31000, TRUE),

-- ── Toys (category_id = 7) ────────────────────────────────────────────────
('LEGO Technic Bugatti Chiron 42083',  '3599 pieces, 1:8 scale, W16 engine, rear wing.',                           449.99,  'LEGO',            7, ARRAY['toys','lego','premium'],                  4.9, 8200, TRUE),
('LEGO Star Wars Millennium Falcon',   '7541 pieces, iconic cockpit, classic minifigs.',                            849.99,  'LEGO',            7, ARRAY['toys','lego','collector'],                4.9, 5700, TRUE),
('Hasbro Monopoly Classic Board Game', 'City deeds, tokens, 2–8 players, 60+ minute game.',                        19.99,   'Hasbro',          7, ARRAY['toys','board-game','classic'],            4.6,35000, TRUE),
('Melissa & Doug Wooden Puzzles Set',  'Set of 4, chunky pieces, self-correcting frame.',                           29.99,   'Melissa & Doug',  7, ARRAY['toys','educational','popular'],           4.7,18000, TRUE),
('Barbie DreamHouse 2023 Edition',     '3 stories, 75+ furniture pieces, elevator, pool.',                         199.99,  'Mattel',          7, ARRAY['toys','dolls','popular'],                 4.6, 9400, TRUE),
('Hot Wheels Ultimate Garage Playset', '4 ft tall, 2-car elevator, parking for 140 cars.',                          99.99,   'Mattel',          7, ARRAY['toys','cars','popular'],                  4.5, 7100, TRUE),
('Funko Pop Iron Man Mark L #285',     'Vinyl bobblehead, 3.75", collectible window box.',                           11.99,   'Funko',           7, ARRAY['toys','collectible','popular'],           4.7,14000, TRUE),
('Play-Doh Ultimate Color Collection', '65 vibrant colors, 1oz cans, non-toxic, resealable.',                       24.99,   'Hasbro',          7, ARRAY['toys','creative','popular'],              4.7,22000, TRUE),
('Nerf Elite 2.0 Commander RD-6',      'Rotating drum, 12 darts included, slam-fire action.',                       19.99,   'Nerf',            7, ARRAY['toys','outdoor','popular'],               4.4,12000, TRUE),
('Ravensburger Puzzle 3000 Pieces',    'Premium quality, glare-free surface, precision cut.',                        39.99,   'Ravensburger',    7, ARRAY['toys','puzzle','popular'],                4.7, 6800, TRUE),
('Schleich Wild Life Animal Set 6pk',  'Hand-painted, realistic figures, ages 3+, durable.',                        34.99,   'Schleich',        7, ARRAY['toys','educational','popular'],           4.8, 8900, TRUE),
('Mattel UNO Flip Card Game',          'Flip deck mechanic, dark side with harsher penalties.',                      9.99,    'Mattel',          7, ARRAY['toys','card-game','popular'],             4.6,28000, TRUE),
('Risk Board Game Classic Edition',    'Strategic conquest, 6 armies, 40+ territories, dice.',                      34.99,   'Hasbro',          7, ARRAY['toys','board-game','classic'],            4.5,14000, TRUE),
('LEGO Friends Heartlake City Hospital','1045 pieces, Emma minidoll, detailed hospital playset.',                   149.99,  'LEGO',            7, ARRAY['toys','lego','popular'],                  4.7, 4200, TRUE),
('VTech Kidizoom Smartwatch DX2',      'Dual camera, video, activity tracker, age 4-12.',                           59.99,   'VTech',           7, ARRAY['toys','educational','popular'],           4.5, 9300, TRUE),
('LeapFrog LeapPad Academy Tablet',    'Educator-approved apps, parental controls, 7" screen.',                     79.99,   'LeapFrog',        7, ARRAY['toys','educational','popular'],           4.3, 5600, TRUE),
('Catan Base Game Strategy',           '3–4 players, 75 min, resource management and trading.',                     44.99,   'Catan',           7, ARRAY['toys','board-game','popular'],            4.8,18000, TRUE),
('Dungeons & Dragons Starter Set',     'Adventure for 2–6, pre-generated characters, 6 dice.',                      19.99,   'Wizards',         7, ARRAY['toys','roleplaying','popular'],           4.7,11000, TRUE),
('Magic: The Gathering Commander Deck','100-card ready-to-play deck, foil commander, tokens.',                       44.99,   'Wizards',         7, ARRAY['toys','card-game','popular'],             4.6, 8400, TRUE),
('Traxxas Slash 1:10 RC Car',          '4WD, 60 mph capable, waterproof electronics, brushless.',                   329.99,  'Traxxas',         7, ARRAY['toys','rc','popular'],                    4.7, 4100, TRUE),
('Exploding Kittens Card Game',        '2–5 players, 15 min, strategic card game.',                                  19.99,   'Exploding Kittens',7, ARRAY['toys','card-game','popular'],            4.6,24000, TRUE),
('Crocodile Dentist Hasbro Game',      'Push teeth, avoid the chomping croc, ages 4+.',                              12.99,   'Hasbro',          7, ARRAY['toys','family','popular'],                4.6, 7900, TRUE),
('Jenga Classic Game',                 '54 hardwood blocks, stacking tower, all ages.',                              14.99,   'Hasbro',          7, ARRAY['toys','classic','popular'],               4.7,32000, TRUE),
('Spin Master Kinetic Sand 6lbs',      'Squishy, never dries out, sandbox included.',                                29.99,   'Spin Master',     7, ARRAY['toys','creative','popular'],              4.6,13500, TRUE),
('LEGO Classic Large Creative Brick Box','1500 pieces, 6 colors, 3 base plates, ages 4+.',                          69.99,   'LEGO',            7, ARRAY['toys','lego','popular'],                  4.8,16000, TRUE),

-- ── Automotive (category_id = 8) ──────────────────────────────────────────
('Garmin Dash Cam 67W 1080p',          'Voice control, 180° lens, Incident Detection, 2" LCD.',                    199.99,  'Garmin',          8, ARRAY['automotive','dashcam','popular'],         4.5, 6800, TRUE),
('NOCO Boost Plus GB40 1000A',         'UltraSafe, works on gas/diesel engines up to 6L.',                          99.95,   'NOCO',            8, ARRAY['automotive','safety','popular'],          4.7,22000, TRUE),
('Anker Roav SmartCharge F2',          '4.8A dual USB-A, FM transmitter, car charger.',                             25.99,   'Anker',           8, ARRAY['automotive','accessories','popular'],     4.4,14000, TRUE),
('Chemical Guys HOL126 Car Wash Kit',  '16oz soap + polish, microfiber mitt, foam gun.',                             59.99,   'Chemical Guys',   8, ARRAY['automotive','detailing','popular'],       4.6, 9200, TRUE),
('Cobra RAD 480i Laser Radar Detector','360° protection, IVT filter, iRadar app, long range.',                      179.95,  'Cobra',           8, ARRAY['automotive','safety','popular'],          4.4, 4100, TRUE),
('Thule T2 Pro XTR 2 Bike Hitch Rack','Holds 2 bikes up to 60 lbs, ramp load, tilt-away.',                         599.95,  'Thule',           8, ARRAY['automotive','accessories','premium'],     4.7, 3400, TRUE),
('WeatherTech FloorLiner Front Row',   'Laser measured, all-weather, OEM fit, anti-slip.',                           89.95,   'WeatherTech',     8, ARRAY['automotive','interior','popular'],        4.8,18000, TRUE),
('Optima YellowTop D34 AGM Battery',   'Deep-cycle + starting, 55 Ah, 750 CCA, spill-proof.',                      219.99,  'Optima',          8, ARRAY['automotive','battery','premium'],         4.6, 5700, TRUE),
('Meguiar''s Ultimate Liquid Wax 16oz','Synthetic polymer, hydrophobic barrier, mirror finish.',                    19.99,   'Meguiar''s',      8, ARRAY['automotive','detailing','popular'],       4.6,12000, TRUE),
('Husky 52" 9-Drawer Rolling Tool Box','1000 lbs capacity, ball-bearing slides, locking castors.',                  549.00,  'Husky',           8, ARRAY['automotive','tools','popular'],           4.6, 3200, TRUE),
('Craftsman 230-Piece Mechanic''s Set','72-tooth ratchets, SAE + metric sockets, blow-mold case.',                  199.00,  'Craftsman',       8, ARRAY['automotive','tools','popular'],           4.6, 7800, TRUE),
('Milwaukee M18 FUEL Drill Driver Kit','1/2" chuck, 1800 in-lbs torque, 2 batteries + charger.',                    249.00,  'Milwaukee',       8, ARRAY['automotive','tools','popular'],           4.8, 9600, TRUE),
('Stanley FatMax 1000A Lithium Starter','Jump start most engines, USB charge port, LED light.',                      99.99,   'Stanley',         8, ARRAY['automotive','safety','popular'],          4.5, 8400, TRUE),
('Yakima FrontLoader Roof Bike Carrier','Holds 1 bike up to 45 lbs, no-tool install, most forks.',                  179.00,  'Yakima',          8, ARRAY['automotive','accessories','popular'],     4.5, 2900, TRUE),
('Mobil 1 Extended Performance 5W-30', 'Full synthetic, 15,000-mile interval, API SP rated.',                       34.97,   'Mobil',           8, ARRAY['automotive','maintenance','popular'],     4.8,16000, TRUE),
('K&N 33-2304 High-Flow Air Filter',   'Drop-in replacement, washable, 10-year warranty.',                          59.99,   'K&N',             8, ARRAY['automotive','performance','popular'],     4.7, 8300, TRUE),
('Innova 3100RS OBD2 Scanner',         'ABS codes, live data, repair solutions, Bluetooth.',                         79.99,   'Innova',          8, ARRAY['automotive','diagnostics','popular'],     4.5, 7100, TRUE),
('Bosch BC1000 Smart Battery Charger', '6-24V, 6-step charge, Li-ion + AGM compatible.',                             49.99,   'Bosch',           8, ARRAY['automotive','maintenance','popular'],     4.6, 5200, TRUE),
('Armor All Car Care Gift Pack',       'Protectant, glass wipe, leather wipe, tire foam.',                           14.97,   'Armor All',       8, ARRAY['automotive','detailing','popular'],       4.4,11000, TRUE),
('Michelin Roadready Tire Inflator',   'Dual-mode, preset PSI auto-off, LED light, 12V.',                           54.99,   'Michelin',        8, ARRAY['automotive','safety','popular'],          4.5, 9600, TRUE),
('AutoVox Solar4 Wireless Backup Camera','Solar charging transmitter, no-wire, 4.3" monitor.',                       79.99,   'AutoVox',         8, ARRAY['automotive','safety','popular'],          4.3, 4800, TRUE),
('Dorman 974-306 TPMS Sensor Universal','Programmable, 315/433MHz switchable, multi-vehicle.',                       39.99,   'Dorman',          8, ARRAY['automotive','maintenance','popular'],     4.5, 3600, TRUE),
('Black+Decker BDCDE120C 20V Drill',   '3/8" chuck, 11-position clutch, 2-speed, LED light.',                       59.99,   'Black+Decker',    8, ARRAY['automotive','tools','popular'],           4.5,14000, TRUE),
('3M Paint Protection Film 6"x72"',   'Clear bra, urethane, self-healing, 3M warranty.',                            29.99,   '3M',              8, ARRAY['automotive','protection','popular'],      4.4, 5900, TRUE),
('Husky Heavy Duty Floor Mats 2-Row',  'HDPE material, raised lip, custom-fit, all-weather.',                        69.97,   'Husky',           8, ARRAY['automotive','interior','popular'],        4.7,12000, TRUE);

-- ============================================================
-- 3. Re-seed ratings (~15-30 per user across 100 users)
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
-- Verify
-- ============================================================
SELECT COUNT(*) AS products FROM products;   -- should be 200
SELECT COUNT(*) AS ratings  FROM ratings;    -- should be ~2000+
