"""
Replace the generic 'Category Product N' rows with 200 real product entries.
Run from the backend/ directory:
    python seed_real_products.py

Requires DATABASE_URL in .env (same as the main app).
"""

import asyncio
import os
import sys

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "")
if not DATABASE_URL:
    sys.exit("DATABASE_URL not set in .env")

# asyncpg expects postgresql:// not postgresql+asyncpg://
ASYNCPG_URL = DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://").replace(
    "postgresql://", "postgresql://"
)

PRODUCTS = [
    # ── Electronics (category_id = 1) ──────────────────────────────────────
    ("Apple iPhone 15 Pro Max 256GB", "Titanium design, A17 Pro chip, 48MP camera system.", 1199.00, "Apple", 1, ["electronics", "smartphone", "bestseller"], 4.8, 3420),
    ("Samsung Galaxy S24 Ultra 512GB", "Built-in S Pen, 200MP camera, Snapdragon 8 Gen 3.", 1299.00, "Samsung", 1, ["electronics", "smartphone", "flagship"], 4.7, 2810),
    ("Sony WH-1000XM5 Headphones", "Industry-leading noise cancelling, 30-hour battery.", 349.99, "Sony", 1, ["electronics", "audio", "bestseller"], 4.8, 5620),
    ("Apple MacBook Pro 14\" M3 Pro", "M3 Pro chip, 18 GB unified memory, Liquid Retina XDR.", 1999.00, "Apple", 1, ["electronics", "laptop", "popular"], 4.9, 1870),
    ("Dell XPS 15 Laptop", "Intel Core i7-13700H, OLED touch display, RTX 4070.", 1799.00, "Dell", 1, ["electronics", "laptop", "popular"], 4.6, 1230),
    ("Sony Alpha A7 IV Mirrorless Camera", "33MP BSI sensor, 4K 60p video, real-time tracking.", 2499.00, "Sony", 1, ["electronics", "camera", "photography"], 4.8, 980),
    ("Apple iPad Pro 12.9\" M2", "Liquid Retina XDR, ProRes video, Wi-Fi 6E.", 1099.00, "Apple", 1, ["electronics", "tablet", "popular"], 4.7, 2150),
    ("Samsung 65\" QLED 4K Smart TV", "Neo QLED, Quantum Matrix Technology, 120Hz.", 1497.00, "Samsung", 1, ["electronics", "tv", "home"], 4.6, 3300),
    ("Apple Watch Series 9 GPS 45mm", "S9 chip, double tap gesture, blood oxygen app.", 429.00, "Apple", 1, ["electronics", "wearable", "bestseller"], 4.7, 4100),
    ("Sony PlayStation 5 Console", "Ultra-high speed SSD, DualSense controller, 4K gaming.", 499.00, "Sony", 1, ["electronics", "gaming", "popular"], 4.9, 8900),
    ("Nintendo Switch OLED Model", "7-inch OLED screen, enhanced audio, 64 GB storage.", 349.99, "Nintendo", 1, ["electronics", "gaming", "portable"], 4.8, 6700),
    ("Bose QuietComfort 45 Headphones", "Quiet and Aware modes, 24-hour battery, EQ adjust.", 279.00, "Bose", 1, ["electronics", "audio", "popular"], 4.6, 4200),
    ("JBL Charge 5 Bluetooth Speaker", "30-hour playtime, IP67 waterproof, powerbank.", 179.99, "JBL", 1, ["electronics", "audio", "outdoor"], 4.7, 3800),
    ("Apple AirPods Pro 2nd Gen", "Active noise cancellation, Adaptive Transparency, H2 chip.", 249.00, "Apple", 1, ["electronics", "audio", "bestseller"], 4.7, 7100),
    ("GoPro HERO12 Black", "5.3K60 video, HyperSmooth 6.0, HDR photo.", 399.99, "GoPro", 1, ["electronics", "camera", "adventure"], 4.5, 2200),
    ("Logitech MX Master 3S Mouse", "8K DPI, quiet clicks, USB-C, MagSpeed scroll.", 99.99, "Logitech", 1, ["electronics", "accessories", "popular"], 4.7, 5400),
    ("Samsung Galaxy Tab S9+", "12.4\" AMOLED, Snapdragon 8 Gen 2, S Pen included.", 999.00, "Samsung", 1, ["electronics", "tablet", "popular"], 4.6, 1560),
    ("LG OLED evo C3 55\" TV", "α9 Gen6 processor, Dolby Vision IQ, NVIDIA G-Sync.", 1296.00, "LG", 1, ["electronics", "tv", "premium"], 4.8, 2780),
    ("Lenovo ThinkPad X1 Carbon Gen 11", "Intel vPro, 14\" IPS, 1 kg, MIL-SPEC tested.", 1549.00, "Lenovo", 1, ["electronics", "laptop", "business"], 4.6, 870),
    ("Canon EOS R6 Mark II", "40fps continuous shooting, IBIS, 4K 60p video.", 2499.00, "Canon", 1, ["electronics", "camera", "professional"], 4.8, 760),
    ("Razer BlackWidow V4 Keyboard", "Razer Yellow linear switches, doubleshot keycaps.", 139.99, "Razer", 1, ["electronics", "gaming", "accessories"], 4.5, 1800),
    ("Samsung Galaxy Watch 6 Classic 47mm", "Rotating bezel, BioActive Sensor, sapphire crystal.", 429.99, "Samsung", 1, ["electronics", "wearable", "premium"], 4.5, 1340),
    ("Anker PowerCore 26800 Power Bank", "26800 mAh, dual USB-C 87W, charges MacBook.", 79.99, "Anker", 1, ["electronics", "accessories", "popular"], 4.6, 9200),
    ("Asus ROG Zephyrus G14 2024", "Ryzen 9 8945HS, RTX 4070, 165Hz OLED, 1.65 kg.", 1799.00, "Asus", 1, ["electronics", "laptop", "gaming"], 4.7, 990),
    ("Amazon Echo Dot 5th Gen", "Improved bass, room temperature sensor, Alexa.", 49.99, "Amazon", 1, ["electronics", "smart-home", "popular"], 4.5, 12300),

    # ── Clothing (category_id = 2) ──────────────────────────────────────────
    ("Levi's 501 Original Fit Jeans", "Classic 5-pocket straight-leg cut, button fly.", 69.50, "Levi's", 2, ["clothing", "jeans", "bestseller"], 4.5, 8900),
    ("Nike Air Force 1 '07 Sneakers", "Stitched overlays, pivot circle outsole, foam midsole.", 90.00, "Nike", 2, ["clothing", "shoes", "classic"], 4.7, 15200),
    ("Adidas Ultraboost 23 Running Shoes", "Primeknit+ upper, BOOST midsole, Continental rubber.", 189.99, "Adidas", 2, ["clothing", "shoes", "running"], 4.6, 6800),
    ("The North Face Nuptse Puffer Jacket", "700-fill-power goose down, recycled materials, stowable.", 279.00, "The North Face", 2, ["clothing", "jacket", "winter"], 4.7, 3400),
    ("Polo Ralph Lauren Classic Fit Polo", "Soft cotton mesh, embroidered pony, ribbed collar.", 89.50, "Ralph Lauren", 2, ["clothing", "polo", "classic"], 4.6, 5600),
    ("Calvin Klein Modern Cotton Hoodie", "Fleece-lined, kangaroo pocket, CK logo print.", 79.99, "Calvin Klein", 2, ["clothing", "hoodie", "casual"], 4.4, 3100),
    ("Tommy Hilfiger Straight Chino Pants", "Stretch cotton, logo button, classic fit.", 69.99, "Tommy Hilfiger", 2, ["clothing", "pants", "casual"], 4.3, 2400),
    ("New Balance 990v6 Sneakers", "ENCAP midsole, pigskin leather, Made in USA.", 184.99, "New Balance", 2, ["clothing", "shoes", "premium"], 4.7, 2800),
    ("Uniqlo Ultra Light Down Jacket", "800 fill-power, 3-way packing, water-repellent.", 99.90, "Uniqlo", 2, ["clothing", "jacket", "lightweight"], 4.6, 7200),
    ("Champion Reverse Weave Sweatshirt", "Reverse-weave construction, C logo, fleece lining.", 59.99, "Champion", 2, ["clothing", "sweatshirt", "casual"], 4.5, 4500),
    ("Levi's Sherpa Trucker Jacket", "Sherpa lining, contrast stitching, button closure.", 109.50, "Levi's", 2, ["clothing", "jacket", "popular"], 4.5, 3700),
    ("Adidas Originals Trefoil T-Shirt", "100% cotton, Trefoil graphic, regular fit.", 30.00, "Adidas", 2, ["clothing", "t-shirt", "casual"], 4.4, 6300),
    ("Nike Dri-FIT Running Shorts 7\"", "Lightweight, mesh liner, zip pocket, UV protection.", 35.00, "Nike", 2, ["clothing", "sports", "running"], 4.5, 4100),
    ("Patagonia R1 Fleece Pullover", "Polartec Power Stretch, flatlock seams, zip neck.", 149.00, "Patagonia", 2, ["clothing", "fleece", "outdoor"], 4.7, 2600),
    ("Converse Chuck Taylor All Star Hi", "Canvas upper, medial eyelets, OrthoLite insole.", 65.00, "Converse", 2, ["clothing", "shoes", "classic"], 4.5, 9400),
    ("Gap Classic Straight Jeans", "Stretch denim, 5-pocket, regular fit.", 59.95, "Gap", 2, ["clothing", "jeans", "popular"], 4.3, 3800),
    ("Ray-Ban Aviator Classic Sunglasses", "Polarized G-15 lens, 58mm, crystal gradient.", 196.00, "Ray-Ban", 2, ["clothing", "accessories", "premium"], 4.6, 5200),
    ("Under Armour UA Tech 2.0 T-Shirt", "Anti-odour tech, ultra-soft fabric, regular fit.", 25.00, "Under Armour", 2, ["clothing", "sports", "popular"], 4.4, 7800),
    ("Columbia Watertight II Rain Jacket", "Omni-Tech waterproof, packable, seam-sealed.", 80.00, "Columbia", 2, ["clothing", "jacket", "outdoor"], 4.5, 3600),
    ("Vans Old Skool Skate Shoes", "Waffle outsole, suede and canvas upper, padded collar.", 70.00, "Vans", 2, ["clothing", "shoes", "classic"], 4.6, 8700),
    ("Lululemon Align Leggings 25\"", "Nulu fabric, four-way stretch, 25\" inseam.", 98.00, "Lululemon", 2, ["clothing", "sports", "women"], 4.8, 11200),
    ("Brooks Ghost 15 Running Shoes", "DNA LOFT v2 cushion, segmented crash pad, neutral.", 139.95, "Brooks", 2, ["clothing", "shoes", "running"], 4.7, 4300),
    ("Dr. Martens 1460 Pascal Boots", "Virginia leather, yellow welt stitch, air-cushioned sole.", 170.00, "Dr. Martens", 2, ["clothing", "boots", "premium"], 4.6, 3200),
    ("Hoka Clifton 9 Running Shoes", "Meta-Rocker geometry, full EVA midsole, 8.9 oz.", 144.95, "Hoka", 2, ["clothing", "shoes", "running"], 4.7, 3900),
    ("Zara Oversized Wool Blend Coat", "70% wool, drop shoulder, single-button closure.", 129.00, "Zara", 2, ["clothing", "coat", "winter"], 4.4, 1800),

    # ── Books (category_id = 3) ─────────────────────────────────────────────
    ("Atomic Habits", "James Clear's practical guide to building good habits.", 16.99, "Penguin", 3, ["books", "self-help", "bestseller"], 4.8, 42000),
    ("The 48 Laws of Power", "Robert Greene's 48 laws distilled from history's most powerful figures.", 21.00, "Penguin", 3, ["books", "self-help", "popular"], 4.6, 18500),
    ("Thinking, Fast and Slow", "Daniel Kahneman on the two systems that drive the way we think.", 17.00, "Farrar", 3, ["books", "psychology", "popular"], 4.6, 22300),
    ("The Psychology of Money", "Morgan Housel's 19 short stories on wealth, greed, and happiness.", 14.99, "Harriman", 3, ["books", "finance", "bestseller"], 4.7, 31000),
    ("Sapiens: A Brief History of Humankind", "Yuval Noah Harari's sweeping narrative of human history.", 16.99, "Harper", 3, ["books", "history", "popular"], 4.6, 35000),
    ("Zero to One", "Peter Thiel's notes on startups and how to build the future.", 14.00, "Crown", 3, ["books", "business", "popular"], 4.5, 19000),
    ("Deep Work", "Cal Newport on rules for focused success in a distracted world.", 15.99, "Grand Central", 3, ["books", "productivity", "popular"], 4.6, 17800),
    ("The Art of War", "Sun Tzu's ancient treatise on military strategy and tactics.", 7.99, "Penguin", 3, ["books", "classic", "strategy"], 4.5, 28000),
    ("Dune", "Frank Herbert's epic science fiction novel about politics and ecology.", 18.99, "Ace", 3, ["books", "sci-fi", "classic"], 4.8, 26500),
    ("The Lean Startup", "Eric Ries on how continuous innovation builds successful businesses.", 16.00, "Crown", 3, ["books", "business", "startup"], 4.5, 14200),
    ("Can't Hurt Me", "David Goggins on mastering your mind and defying the odds.", 18.00, "Lioncrest", 3, ["books", "motivation", "bestseller"], 4.8, 27600),
    ("Rich Dad Poor Dad", "Robert Kiyosaki on what the rich teach their kids about money.", 12.99, "Plata", 3, ["books", "finance", "classic"], 4.5, 38000),
    ("The Alchemist", "Paulo Coelho's mystical story of Santiago, an Andalusian shepherd.", 12.00, "HarperOne", 3, ["books", "fiction", "classic"], 4.7, 45000),
    ("Educated", "Tara Westover's memoir of growing up in a survivalist family in Idaho.", 16.99, "Random House", 3, ["books", "memoir", "popular"], 4.8, 23000),
    ("The Power of Now", "Eckhart Tolle's guide to spiritual enlightenment through presence.", 14.39, "New World", 3, ["books", "spirituality", "popular"], 4.6, 20100),
    ("Steve Jobs", "Walter Isaacson's definitive biography of the Apple founder.", 17.99, "Simon", 3, ["books", "biography", "popular"], 4.7, 19400),
    ("The 4-Hour Work Week", "Timothy Ferriss on escaping the 9-5 and living anywhere.", 16.99, "Harmony", 3, ["books", "lifestyle", "popular"], 4.4, 17200),
    ("Principles: Life and Work", "Ray Dalio's fundamental truths and how to apply them.", 21.99, "Simon", 3, ["books", "business", "popular"], 4.6, 12800),
    ("Becoming", "Michelle Obama's intimate memoir of her life and years in the White House.", 16.99, "Crown", 3, ["books", "memoir", "bestseller"], 4.9, 31500),
    ("1984", "George Orwell's dystopian novel about surveillance and totalitarianism.", 9.99, "Penguin", 3, ["books", "fiction", "classic"], 4.7, 52000),
    ("The Subtle Art of Not Giving a F*ck", "Mark Manson on a counterintuitive approach to living a good life.", 14.99, "Harper", 3, ["books", "self-help", "popular"], 4.5, 28400),
    ("How to Win Friends and Influence People", "Dale Carnegie's timeless guide to social success.", 14.99, "Simon", 3, ["books", "self-help", "classic"], 4.7, 40000),
    ("The Hitchhiker's Guide to the Galaxy", "Douglas Adams' comedic science fiction series omnibus.", 14.99, "Del Rey", 3, ["books", "sci-fi", "humor"], 4.8, 33000),
    ("Meditations", "Marcus Aurelius' private notes on Stoic philosophy.", 8.99, "Modern Library", 3, ["books", "philosophy", "classic"], 4.8, 22000),
    ("The Body Keeps the Score", "Bessel van der Kolk on how trauma reshapes body and brain.", 18.99, "Penguin", 3, ["books", "psychology", "popular"], 4.8, 19800),

    # ── Home & Kitchen (category_id = 4) ───────────────────────────────────
    ("Instant Pot Duo 7-in-1 6Qt", "Pressure cooker, slow cooker, rice cooker, steamer.", 89.99, "Instant Pot", 4, ["home", "kitchen", "bestseller"], 4.7, 42000),
    ("Dyson V15 Detect Cordless Vacuum", "Laser dust detection, HEPA filtration, 60-min runtime.", 699.99, "Dyson", 4, ["home", "cleaning", "premium"], 4.7, 5400),
    ("KitchenAid Artisan 5Qt Stand Mixer", "10 attachments, tilt-head, 325W, dough hook + whisk.", 449.99, "KitchenAid", 4, ["home", "kitchen", "popular"], 4.8, 18000),
    ("Nespresso Vertuo Next Coffee Machine", "Centrifusion tech, 5 cup sizes, milk frother included.", 179.00, "Nespresso", 4, ["home", "coffee", "popular"], 4.5, 9800),
    ("Le Creuset 5.5Qt Dutch Oven", "Enameled cast iron, even heat distribution, oven safe.", 419.95, "Le Creuset", 4, ["home", "cookware", "premium"], 4.9, 6700),
    ("Vitamix 5200 Blender", "Variable speed, 64 oz container, 7-year warranty.", 549.00, "Vitamix", 4, ["home", "kitchen", "premium"], 4.7, 8200),
    ("Ninja Foodi 9-in-1 Air Fryer 6.5Qt", "Pressure cook, air fry, bake, broil, dehydrate.", 199.99, "Ninja", 4, ["home", "kitchen", "popular"], 4.5, 12400),
    ("Philips Hue White & Color Starter Kit", "4 A19 bulbs, Bridge, 16 million colors, voice control.", 199.99, "Philips", 4, ["home", "smart-home", "popular"], 4.6, 7800),
    ("iRobot Roomba j7+ Self-Emptying", "iRobot OS, PrecisionVision, Clean Base, 60-day bin.", 599.99, "iRobot", 4, ["home", "cleaning", "smart"], 4.4, 4100),
    ("Weber Spirit II E-310 Gas Grill", "3 burners, 529 sq in, Flavorizer bars, GS4 grilling.", 569.00, "Weber", 4, ["home", "outdoor", "popular"], 4.7, 5600),
    ("Breville Barista Express Espresso", "Integrated conical burr grinder, 15 bars, steam wand.", 699.95, "Breville", 4, ["home", "coffee", "premium"], 4.7, 7100),
    ("All-Clad D3 Stainless 10-Piece Cookware", "Tri-ply construction, oven safe to 600°F, dishwasher safe.", 599.99, "All-Clad", 4, ["home", "cookware", "premium"], 4.8, 3400),
    ("Dyson Purifier Cool TP07", "HEPA+Carbon filter, formaldehyde sensing, 350° oscillation.", 549.99, "Dyson", 4, ["home", "air-quality", "premium"], 4.5, 2900),
    ("Cuisinart 14-Cup Food Processor", "720W motor, 4 stainless blades, dishwasher-safe parts.", 199.99, "Cuisinart", 4, ["home", "kitchen", "popular"], 4.5, 6300),
    ("COSORI Air Fryer Max XL 5.8Qt", "1700W, 11 presets, shake reminder, COSORI app.", 119.99, "COSORI", 4, ["home", "kitchen", "popular"], 4.6, 21000),
    ("Calphalon Classic Nonstick 10-Piece", "Hard-anodized aluminum, 2-layer nonstick interior.", 199.99, "Calphalon", 4, ["home", "cookware", "popular"], 4.5, 5800),
    ("OXO SoftWorks Mixing Bowl Set", "Non-slip base, angled measurement markers, 3-piece.", 34.99, "OXO", 4, ["home", "kitchen", "popular"], 4.7, 9200),
    ("Google Nest Learning Thermostat", "Auto-schedule, remote control, energy history.", 249.00, "Google", 4, ["home", "smart-home", "popular"], 4.6, 11000),
    ("Brita Large 10-Cup Water Pitcher", "BPA-free, reduces chlorine taste, indicator, 2 filters.", 34.99, "Brita", 4, ["home", "kitchen", "popular"], 4.5, 15600),
    ("Lodge 12\" Cast Iron Skillet", "Pre-seasoned, dual handles, US-made, oven safe.", 44.90, "Lodge", 4, ["home", "cookware", "classic"], 4.8, 28000),
    ("Keurig K-Elite Coffee Maker", "Strong brew, iced coffee mode, 75 oz reservoir.", 169.99, "Keurig", 4, ["home", "coffee", "popular"], 4.4, 12400),
    ("Shark Navigator Lift-Away NV356E", "HEPA filter, detachable canister, swivel steering.", 149.99, "Shark", 4, ["home", "cleaning", "popular"], 4.5, 14800),
    ("Zojirushi Stainless Mug 16oz", "SlickSteel interior, 6h hot/12h cold, seamless lid.", 34.99, "Zojirushi", 4, ["home", "kitchen", "popular"], 4.8, 7600),
    ("Waterpik Aquarius Water Flosser", "10 pressure settings, 7 tips included, 90-sec timer.", 79.99, "Waterpik", 4, ["home", "health", "popular"], 4.5, 17200),
    ("Rubbermaid Brilliance Storage Set 22pc", "Airtight lids, BPA-free, microwave safe, stack-friendly.", 49.99, "Rubbermaid", 4, ["home", "kitchen", "popular"], 4.6, 13500),

    # ── Sports (category_id = 5) ─────────────────────────────────────────────
    ("Peloton Bike+ Indoor Cycling Bike", "24\" rotating HD touchscreen, auto-resistance, 2 speakers.", 2495.00, "Peloton", 5, ["sports", "fitness", "premium"], 4.7, 4300),
    ("TRX GO Suspension Trainer System", "Lightweight, 5 anchor options, 50+ exercises guide.", 149.95, "TRX", 5, ["sports", "fitness", "popular"], 4.6, 7800),
    ("Bowflex SelectTech 552 Dumbbells", "Adjusts from 5–52.5 lbs, 15 weight settings, space-saving.", 549.00, "Bowflex", 5, ["sports", "fitness", "popular"], 4.7, 6500),
    ("Garmin Forerunner 965 GPS Watch", "AMOLED display, Training Readiness, triathlon mode.", 599.99, "Garmin", 5, ["sports", "wearable", "premium"], 4.7, 3100),
    ("Nike Metcon 9 Training Shoes", "Wide, flat heel, Hyperlift insert, rubber outsole.", 130.00, "Nike", 5, ["sports", "shoes", "training"], 4.5, 4700),
    ("Fitbit Charge 6 Fitness Tracker", "Built-in GPS, ECG app, 7-day battery, Google integration.", 159.95, "Fitbit", 5, ["sports", "wearable", "popular"], 4.4, 8200),
    ("Hydro Flask 32oz Wide Mouth", "TempShield double-wall, Flex Strap, dishwasher safe.", 49.95, "Hydro Flask", 5, ["sports", "outdoor", "popular"], 4.7, 24000),
    ("Manduka PRO Yoga Mat 6mm", "Lifetime guarantee, non-slip, 71\" x 24\", 7 lbs.", 120.00, "Manduka", 5, ["sports", "yoga", "premium"], 4.7, 9400),
    ("Polar H10 Heart Rate Sensor", "Medical-grade ECG accuracy, Bluetooth + ANT+, 5kHz.", 89.99, "Polar", 5, ["sports", "fitness", "popular"], 4.6, 6200),
    ("Callaway Rogue ST Max Driver", "Jailbreak AI Speed Frame, Triaxial carbon crown, 460cc.", 529.99, "Callaway", 5, ["sports", "golf", "premium"], 4.6, 2100),
    ("Wilson Clash 100 Pro v2 Tennis Racket", "FreeFlex + StableSmart tech, 100 sq in, 11.2 oz.", 229.99, "Wilson", 5, ["sports", "tennis", "popular"], 4.6, 1800),
    ("Lululemon Surge Short 6\"", "Swift fabric, liner with pouch, sweat-wicking.", 68.00, "Lululemon", 5, ["sports", "clothing", "popular"], 4.6, 5300),
    ("Under Armour HOVR Phantom 3", "UA HOVR cushioning, MapMyRun connected, molded heel.", 140.00, "Under Armour", 5, ["sports", "shoes", "running"], 4.5, 3600),
    ("Yeti Roadie 24 Hard Cooler", "Dry Ice compatible, T-Rex lid latches, 24 qt.", 249.99, "Yeti", 5, ["sports", "outdoor", "premium"], 4.7, 3800),
    ("Theragun Prime Massage Gun", "QuietForce, 5 attachments, 16mm amplitude, Bluetooth.", 299.00, "Theragun", 5, ["sports", "recovery", "popular"], 4.6, 7100),
    ("TaylorMade Stealth 2 Iron Set (5-PW)", "Thru-Slot Speed Pocket, ECHO Damping, steel shaft.", 899.99, "TaylorMade", 5, ["sports", "golf", "premium"], 4.7, 1400),
    ("Osprey Atmos AG 65 Backpack", "Anti-Gravity suspension, mesh back panel, 65 L.", 320.00, "Osprey", 5, ["sports", "outdoor", "premium"], 4.8, 2900),
    ("SKLZ Agility Ladder 8-Rung", "Adjustable 12\" rungs, heavy-duty straps, carry bag.", 29.99, "SKLZ", 5, ["sports", "training", "popular"], 4.6, 8500),
    ("Coleman Classic Propane Stove 2-Burner", "20000 BTU, wind-baffled burners, adjustable valves.", 59.99, "Coleman", 5, ["sports", "outdoor", "camping"], 4.5, 12700),
    ("Nautilus R618 Recumbent Bike", "25 resistance levels, 29 programs, media shelf, USB.", 999.00, "Nautilus", 5, ["sports", "fitness", "popular"], 4.4, 2200),
    ("Rogue Ohio Power Bar", "1500lb rating, 28.5mm shaft, zinc coated, dual knurl.", 295.00, "Rogue", 5, ["sports", "strength", "premium"], 4.9, 1900),
    ("REI Co-op Trail Hut 4 Tent", "Double-wall, freestanding, 2 doors + vestibules, 7.5 lbs.", 399.00, "REI", 5, ["sports", "camping", "popular"], 4.6, 1600),
    ("NordicTrack Commercial 1750 Treadmill", "iFIT coach, 14\" HD touchscreen, 22 mph, 40 workouts.", 1999.00, "NordicTrack", 5, ["sports", "fitness", "premium"], 4.5, 3400),
    ("Titleist Pro V1 Golf Balls (12pk)", "High trajectory, drop-and-stop short game, ionomer casing.", 54.99, "Titleist", 5, ["sports", "golf", "popular"], 4.8, 14000),
    ("Power Systems Battle Rope 1.5\" x 50ft", "Poly Dacron, anchor strap included, HIIT workouts.", 99.99, "Power Systems", 5, ["sports", "training", "popular"], 4.6, 3800),

    # ── Beauty (category_id = 6) ─────────────────────────────────────────────
    ("Dyson Airwrap Multi-Styler Complete", "Coanda effect, 6 attachments, curl + smooth + dry.", 599.99, "Dyson", 6, ["beauty", "hair", "premium"], 4.6, 12000),
    ("La Mer Moisturizing Soft Cream 2oz", "Miracle Broth, 24-hour hydration, firming.", 390.00, "La Mer", 6, ["beauty", "skincare", "luxury"], 4.6, 3200),
    ("Charlotte Tilbury Magic Cream 50ml", "8 active skincare ingredients, brightening, SPF 15.", 100.00, "Charlotte Tilbury", 6, ["beauty", "skincare", "popular"], 4.6, 5400),
    ("NARS Soft Matte Complete Foundation", "24-hour wear, SPF 10, 45 inclusive shades.", 49.00, "NARS", 6, ["beauty", "makeup", "popular"], 4.5, 7200),
    ("Drunk Elephant C-Firma Fresh Serum", "15% L-ascorbic acid, ferulic acid, brightening.", 90.00, "Drunk Elephant", 6, ["beauty", "skincare", "popular"], 4.5, 8100),
    ("Tatcha The Water Cream 50ml", "Oil-free, Japanese botanicals, pore-refining.", 72.00, "Tatcha", 6, ["beauty", "skincare", "luxury"], 4.7, 6800),
    ("Sunday Riley Good Genes Lactic Acid", "High potency, purified lactic acid, plumping.", 85.00, "Sunday Riley", 6, ["beauty", "skincare", "popular"], 4.5, 5900),
    ("Olaplex No.3 Hair Perfector 250ml", "At-home bond builder, reduces breakage, weekly.", 30.00, "Olaplex", 6, ["beauty", "hair", "bestseller"], 4.7, 19000),
    ("Tom Ford Tobacco Vanille EDP 50ml", "Oriental, tobacco, vanilla, cocoa — Private Blend.", 280.00, "Tom Ford", 6, ["beauty", "fragrance", "luxury"], 4.8, 4700),
    ("Chanel No.5 Eau de Parfum 50ml", "Floral aldehyde, jasmine, rose, sandalwood base.", 150.00, "Chanel", 6, ["beauty", "fragrance", "classic"], 4.7, 8900),
    ("Giorgio Armani Si Passione EDP 50ml", "Blackcurrant nectar, Freesia, rose, Cashmere Wood.", 105.00, "Armani", 6, ["beauty", "fragrance", "popular"], 4.6, 4200),
    ("Urban Decay Naked 3 Palette", "12 rose-hued neutrals, longwear, two full-size brushes.", 54.00, "Urban Decay", 6, ["beauty", "makeup", "popular"], 4.6, 11200),
    ("The Ordinary Retinol 1% in Squalane", "High-strength retinol, squalane carrier, resurfacing.", 11.90, "The Ordinary", 6, ["beauty", "skincare", "popular"], 4.4, 14000),
    ("CeraVe Moisturizing Cream 19oz", "MVE tech, ceramides, hyaluronic acid, fragrance-free.", 19.97, "CeraVe", 6, ["beauty", "skincare", "bestseller"], 4.8, 42000),
    ("Paula's Choice 2% BHA Liquid Exfoliant", "Salicylic acid, unclogs pores, reduces redness, 4oz.", 34.00, "Paula's Choice", 6, ["beauty", "skincare", "popular"], 4.7, 16000),
    ("Bioderma Sensibio H2O 500ml", "Micelle solution, removes makeup, soothes sensitive skin.", 20.00, "Bioderma", 6, ["beauty", "skincare", "popular"], 4.7, 22000),
    ("Maybelline Fit Me Matte Foundation", "Oil-control, blurs pores, natural finish, 40 shades.", 8.97, "Maybelline", 6, ["beauty", "makeup", "popular"], 4.4, 28000),
    ("L'Oréal Elvive Extraordinary Oil", "6 rare oils blend, shine serum, 3.4 fl oz.", 12.99, "L'Oréal", 6, ["beauty", "hair", "popular"], 4.5, 13000),
    ("Neutrogena Rapid Wrinkle Repair Retinol", "Retinol SA, glucose complex, hyaluronic acid, 1oz.", 22.97, "Neutrogena", 6, ["beauty", "skincare", "popular"], 4.4, 18000),
    ("Mario Badescu Facial Spray Rose Water", "Aloe vera, herbs, rose water mist, 4oz bottle.", 9.00, "Mario Badescu", 6, ["beauty", "skincare", "popular"], 4.6, 24000),
    ("e.l.f. Halo Glow Liquid Filter", "Hyaluronic acid, squalane, buildable radiance, 8 shades.", 14.00, "e.l.f.", 6, ["beauty", "makeup", "popular"], 4.5, 19000),
    ("Foreo Luna 4 Face Cleansing Brush", "T-Sonic pulsations, silicone, 300 uses per charge.", 199.00, "Foreo", 6, ["beauty", "skincare", "premium"], 4.5, 6700),
    ("Estée Lauder Advanced Night Repair 1oz", "75 patents, strengthens barrier overnight, serum.", 115.00, "Estée Lauder", 6, ["beauty", "skincare", "luxury"], 4.7, 9800),
    ("Nioxin System 2 Hair Care Kit", "Scalp + hair treatment for natural hair thinning.", 50.00, "Nioxin", 6, ["beauty", "hair", "popular"], 4.4, 7200),
    ("Revlon One-Step Hair Dryer & Brush", "Oval brush, ionic tech, tourmaline ceramic coating.", 59.99, "Revlon", 6, ["beauty", "hair", "bestseller"], 4.5, 31000),

    # ── Toys (category_id = 7) ───────────────────────────────────────────────
    ("LEGO Technic Bugatti Chiron 42083", "3599 pieces, 1:8 scale, W16 engine, rear wing.", 449.99, "LEGO", 7, ["toys", "lego", "premium"], 4.9, 8200),
    ("LEGO Star Wars Millennium Falcon 75192", "7541 pieces, iconic cockpit, minifigs, display stand.", 849.99, "LEGO", 7, ["toys", "lego", "collector"], 4.9, 5700),
    ("Hasbro Monopoly Classic Board Game", "City deeds, tokens, 2–8 players, 60+ min.", 19.99, "Hasbro", 7, ["toys", "board-game", "classic"], 4.6, 35000),
    ("Melissa & Doug 100-Piece Wooden Puzzles", "Set of 4, chunky pieces, self-correcting frame.", 29.99, "Melissa & Doug", 7, ["toys", "educational", "popular"], 4.7, 18000),
    ("Barbie DreamHouse 2023 Edition", "3 stories, 75+ furniture pieces, elevator, pool.", 199.99, "Mattel", 7, ["toys", "dolls", "popular"], 4.6, 9400),
    ("Hot Wheels Ultimate Garage Playset", "4 ft tall, 2-car elevator, parking for 140 cars.", 99.99, "Mattel", 7, ["toys", "cars", "popular"], 4.5, 7100),
    ("Funko Pop Iron Man Mark L #285", "Vinyl bobblehead, 3.75\", window box.", 11.99, "Funko", 7, ["toys", "collectible", "popular"], 4.7, 14000),
    ("Play-Doh Ultimate Color Collection 65pk", "65 vibrant colors, 1oz cans, non-toxic, resealable.", 24.99, "Hasbro", 7, ["toys", "creative", "popular"], 4.7, 22000),
    ("Nerf Elite 2.0 Commander RD-6", "Rotating drum, 12 darts, slam-fire action.", 19.99, "Nerf", 7, ["toys", "outdoor", "popular"], 4.4, 12000),
    ("Ravensburger Puzzle 3000 pieces", "Premium quality, glare-free, precision cut, adult.", 39.99, "Ravensburger", 7, ["toys", "puzzle", "popular"], 4.7, 6800),
    ("Schleich Wild Life Animal Set 6pk", "Hand-painted, realistic, ages 3+, durable plastic.", 34.99, "Schleich", 7, ["toys", "educational", "popular"], 4.8, 8900),
    ("Mattel UNO Flip Card Game", "Flip deck mechanic, dark side with harsher penalties.", 9.99, "Mattel", 7, ["toys", "card-game", "popular"], 4.6, 28000),
    ("Risk Board Game Classic Edition", "Strategic conquest, 6 armies, 40+ territories, dice.", 34.99, "Hasbro", 7, ["toys", "board-game", "classic"], 4.5, 14000),
    ("LEGO Friends Heartlake City Hospital", "1045 pieces, Emma minidoll, hospital playset.", 149.99, "LEGO", 7, ["toys", "lego", "popular"], 4.7, 4200),
    ("VTech Kidizoom Smartwatch DX2", "Dual camera, video, activity tracker, age 4-12.", 59.99, "VTech", 7, ["toys", "educational", "popular"], 4.5, 9300),
    ("LeapFrog LeapPad Academy Tablet", "Educator-approved apps, parental controls, 7\" screen.", 79.99, "LeapFrog", 7, ["toys", "educational", "popular"], 4.3, 5600),
    ("Catan Base Game Strategy", "3–4 players, 75 min, resource management, trading.", 44.99, "Catan", 7, ["toys", "board-game", "popular"], 4.8, 18000),
    ("Dungeons & Dragons Starter Set", "Adventure for 2–6, pre-generated characters, 6 dice.", 19.99, "Wizards", 7, ["toys", "roleplaying", "popular"], 4.7, 11000),
    ("Magic: The Gathering Commander Deck", "100-card ready-to-play deck, foil commander, tokens.", 44.99, "Wizards", 7, ["toys", "card-game", "popular"], 4.6, 8400),
    ("Remote Control Car 1:10 Traxxas Slash", "4WD, 60 mph capable, waterproof electronics.", 329.99, "Traxxas", 7, ["toys", "rc", "popular"], 4.7, 4100),
    ("Exploding Kittens Card Game", "2–5 players, 15 min, strategic card game, NSFW edition.", 19.99, "Exploding Kittens", 7, ["toys", "card-game", "popular"], 4.6, 24000),
    ("Crocodile Dentist Hasbro Game", "Push teeth, avoid the chomping croc, ages 4+, 2+ players.", 12.99, "Hasbro", 7, ["toys", "family", "popular"], 4.6, 7900),
    ("Jenga Classic Game", "54 hardwood blocks, stacking tower, all ages.", 14.99, "Hasbro", 7, ["toys", "classic", "popular"], 4.7, 32000),
    ("Spin Master Kinetic Sand 6lbs", "Squishy, never dries out, sandbox included.", 29.99, "Spin Master", 7, ["toys", "creative", "popular"], 4.6, 13500),
    ("LEGO Classic Large Creative Brick Box", "1500 pieces, 6 colors, 3 base plates, ages 4+.", 69.99, "LEGO", 7, ["toys", "lego", "popular"], 4.8, 16000),

    # ── Automotive (category_id = 8) ────────────────────────────────────────
    ("Garmin Dash Cam 67W 1080p", "Voice control, 180° lens, Incident Detection, 2\" LCD.", 199.99, "Garmin", 8, ["automotive", "dashcam", "popular"], 4.5, 6800),
    ("NOCO Boost Plus GB40 1000A Jump Starter", "UltraSafe, works on gas/diesel engines up to 6L.", 99.95, "NOCO", 8, ["automotive", "safety", "popular"], 4.7, 22000),
    ("Anker Roav SmartCharge F2 Car Charger", "4.8A, 2 USB-A, FM transmitter, 0–100% charge.", 25.99, "Anker", 8, ["automotive", "accessories", "popular"], 4.4, 14000),
    ("Chemical Guys HOL126 Car Wash Kit", "16 oz soap + polish, microfiber mitt, foam gun.", 59.99, "Chemical Guys", 8, ["automotive", "detailing", "popular"], 4.6, 9200),
    ("Cobra RAD 480i Laser Radar Detector", "360° protection, IVT filter, iRadar app, long range.", 179.95, "Cobra", 8, ["automotive", "safety", "popular"], 4.4, 4100),
    ("Thule T2 Pro XTR 2 Bike Hitch Rack", "Holds 2 bikes up to 60 lbs, ramp load, tilt-away.", 599.95, "Thule", 8, ["automotive", "accessories", "premium"], 4.7, 3400),
    ("WeatherTech FloorLiner Front Row", "Laser measured, all-weather, OEM fit, anti-slip.", 89.95, "WeatherTech", 8, ["automotive", "interior", "popular"], 4.8, 18000),
    ("Optima YellowTop D34 AGM Battery", "Deep-cycle + starting, 55 Ah, 750 CCA, spill-proof.", 219.99, "Optima", 8, ["automotive", "battery", "premium"], 4.6, 5700),
    ("Meguiar's Ultimate Liquid Wax 16oz", "Synthetic polymer, hydrophobic barrier, mirror finish.", 19.99, "Meguiar's", 8, ["automotive", "detailing", "popular"], 4.6, 12000),
    ("Husky 52\" 9-Drawer Rolling Tool Box", "1000 lbs capacity, ball-bearing slides, locking castors.", 549.00, "Husky", 8, ["automotive", "tools", "popular"], 4.6, 3200),
    ("Craftsman 230-Piece Mechanic's Tool Set", "72-tooth ratchets, SAE + metric, blow-mold case.", 199.00, "Craftsman", 8, ["automotive", "tools", "popular"], 4.6, 7800),
    ("Milwaukee M18 FUEL Drill Driver Kit", "1/2\" chuck, 1800 in-lbs torque, 2 batteries, charger.", 249.00, "Milwaukee", 8, ["automotive", "tools", "popular"], 4.8, 9600),
    ("Stanley FatMax 1000A Lithium Starter", "Jump start most engines, USB charge, LED light.", 99.99, "Stanley", 8, ["automotive", "safety", "popular"], 4.5, 8400),
    ("Yakima FrontLoader Roof Bike Carrier", "Holds 1 bike up to 45 lbs, no-tool install, fits most forks.", 179.00, "Yakima", 8, ["automotive", "accessories", "popular"], 4.5, 2900),
    ("Mobil 1 Extended Performance 5W-30 5Qt", "Full synthetic, 15,000-mile interval, API SP.", 34.97, "Mobil", 8, ["automotive", "maintenance", "popular"], 4.8, 16000),
    ("K&N 33-2304 High-Flow Air Filter", "Drop-in replacement, washable, 10-year warranty, +6 HP.", 59.99, "K&N", 8, ["automotive", "performance", "popular"], 4.7, 8300),
    ("Innova 3100RS OBD2 Scanner", "ABS codes, live data, repair solutions, Bluetooth.", 79.99, "Innova", 8, ["automotive", "diagnostics", "popular"], 4.5, 7100),
    ("Bosch BC1000 Smart Battery Charger", "6–24V, 6-step charge, Li-ion + AGM compatible.", 49.99, "Bosch", 8, ["automotive", "maintenance", "popular"], 4.6, 5200),
    ("Armor All Car Care Gift Pack", "Protectant, glass wipe, leather wipe, tire foam.", 14.97, "Armor All", 8, ["automotive", "detailing", "popular"], 4.4, 11000),
    ("Michelin 12308 Roadready Tire Inflator", "Dual-mode, preset PSI auto-off, LED light.", 54.99, "Michelin", 8, ["automotive", "safety", "popular"], 4.5, 9600),
    ("AutoVox Solar4 Wireless Backup Camera", "Solar charging transmitter, no-wire, 4.3\" monitor.", 79.99, "AutoVox", 8, ["automotive", "safety", "popular"], 4.3, 4800),
    ("Dorman 974-306 TPMS Sensor Universal", "Programmable, 315/433MHz switchable, multi-vehicle.", 39.99, "Dorman", 8, ["automotive", "maintenance", "popular"], 4.5, 3600),
    ("Black+Decker BDCDE120C 20V Drill", "3/8\" chuck, 11-position clutch, 2-speed, LED light.", 59.99, "Black+Decker", 8, ["automotive", "tools", "popular"], 4.5, 14000),
    ("3M Paint Protection Film 6\" x 72\"", "Clear bra, urethane, self-healing, 3M warranty.", 29.99, "3M", 8, ["automotive", "protection", "popular"], 4.4, 5900),
    ("Husky Heavy Duty Floor Mats 2-Row Set", "HDPE material, raised lip, custom-fit, all-weather.", 69.97, "Husky", 8, ["automotive", "interior", "popular"], 4.7, 12000),
]


import asyncpg


async def main():
    conn = await asyncpg.connect(ASYNCPG_URL)
    try:
        # Truncate old generic products and reset ratings that depend on them
        await conn.execute("DELETE FROM ratings")
        await conn.execute("DELETE FROM products")
        await conn.execute("SELECT setval('products_id_seq', 1, false)")
        print("Cleared old products and ratings.")

        rows_inserted = 0
        for name, description, price, brand, category_id, tags, avg_rating, rating_count in PRODUCTS:
            await conn.execute(
                """
                INSERT INTO products
                  (name, description, price, brand, category_id, tags, avg_rating, rating_count, is_active)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, TRUE)
                """,
                name, description, price, brand, category_id, tags,
                avg_rating, rating_count,
            )
            rows_inserted += 1

        print(f"Inserted {rows_inserted} real products.")

        # Re-seed ratings (~15–30 per user, random products)
        await conn.execute("""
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
            ON CONFLICT (user_id, product_id) DO NOTHING
        """)
        rating_count_db = await conn.fetchval("SELECT COUNT(*) FROM ratings")
        print(f"Re-seeded {rating_count_db} ratings.")

    finally:
        await conn.close()


if __name__ == "__main__":
    asyncio.run(main())
