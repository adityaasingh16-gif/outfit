"""
Virtual Outfit Stylist - Python Flask Backend
Run: pip install flask && python app.py
Then open index.html in your browser (or visit http://localhost:5000)
"""

from flask import Flask, request, jsonify, send_from_directory
import random
import os

app = Flask(__name__, static_folder='.')

# ─── Data ────────────────────────────────────────────────────────────────────

OUTFITS = {
    "casual": {
        "summer": [
            {"top": "White Linen Shirt", "bottom": "Light Denim Shorts", "shoes": "White Sneakers", "accessory": "Straw Hat", "color_palette": ["#F5E6D3", "#87CEEB", "#FFFFFF"], "vibe": "Beach Ready"},
            {"top": "Striped Crop Tee", "bottom": "High-Waist Linen Pants", "shoes": "Espadrilles", "accessory": "Woven Tote", "color_palette": ["#FFD700", "#FF6B6B", "#FFFFFF"], "vibe": "Sunny Breezy"},
            {"top": "Floral Slip Dress", "bottom": None, "shoes": "Flat Sandals", "accessory": "Delicate Gold Necklace", "color_palette": ["#FF9EBC", "#A8E6CF", "#FFD3A5"], "vibe": "Garden Party"},
        ],
        "winter": [
            {"top": "Chunky Knit Sweater", "bottom": "Dark Corduroy Trousers", "shoes": "Chelsea Boots", "accessory": "Wool Scarf", "color_palette": ["#8B4513", "#2F4F4F", "#D2691E"], "vibe": "Cozy Cabin"},
            {"top": "Turtleneck Pullover", "bottom": "Wide-Leg Jeans", "shoes": "Suede Ankle Boots", "accessory": "Beanie Hat", "color_palette": ["#708090", "#2C3E50", "#ECF0F1"], "vibe": "Nordic Cool"},
            {"top": "Oversized Flannel Shirt", "bottom": "Slim Chinos", "shoes": "Leather Loafers", "accessory": "Leather Watch", "color_palette": ["#8B0000", "#2F4F4F", "#F5DEB3"], "vibe": "Rustic Charm"},
        ],
        "spring": [
            {"top": "Pastel Button-Down", "bottom": "White Straight-Leg Jeans", "shoes": "Canvas Sneakers", "accessory": "Silk Scrunchie", "color_palette": ["#DDA0DD", "#98FB98", "#FFF0F5"], "vibe": "Fresh Bloom"},
            {"top": "Denim Jacket + Basic Tee", "bottom": "Floral Mini Skirt", "shoes": "Platform Sandals", "accessory": "Crossbody Bag", "color_palette": ["#4682B4", "#FFB6C1", "#FFFACD"], "vibe": "Effortlessly Cool"},
        ],
        "autumn": [
            {"top": "Camel Trench Coat + Turtleneck", "bottom": "Plaid Trousers", "shoes": "Oxford Shoes", "accessory": "Leather Gloves", "color_palette": ["#C19A6B", "#8B4513", "#2F4F4F"], "vibe": "Literary Autumn"},
            {"top": "Vintage Band Tee", "bottom": "Burnt Orange Corduroy", "shoes": "Doc Martens", "accessory": "Canvas Tote", "color_palette": ["#FF8C00", "#8B0000", "#2C2C2C"], "vibe": "Indie Vibes"},
        ],
    },
    "formal": {
        "summer": [
            {"top": "Linen Blazer + White Blouse", "bottom": "Tailored Linen Trousers", "shoes": "Block Heel Mules", "accessory": "Statement Earrings", "color_palette": ["#F5F5DC", "#FFFFFF", "#D4AF37"], "vibe": "Power Brunch"},
            {"top": "Silk Slip Dress", "bottom": None, "shoes": "Strappy Heeled Sandals", "accessory": "Clutch Bag", "color_palette": ["#FFD700", "#FFF8DC", "#C0A000"], "vibe": "Golden Hour"},
        ],
        "winter": [
            {"top": "Structured Wool Blazer + Silk Blouse", "bottom": "Pencil Skirt", "shoes": "Pointed-Toe Heels", "accessory": "Pearl Necklace", "color_palette": ["#2F2F2F", "#FFFFFF", "#C0C0C0"], "vibe": "Corporate Chic"},
            {"top": "Velvet Blazer + Satin Cami", "bottom": "Wide-Leg Formal Pants", "shoes": "Velvet Loafers", "accessory": "Diamond Studs", "color_palette": ["#4B0082", "#2C0040", "#D4AF37"], "vibe": "Midnight Elegance"},
        ],
        "spring": [
            {"top": "Pastel Blazer Set", "bottom": "Matching Trousers", "shoes": "Pointed Ballet Flats", "accessory": "Simple Chain Bracelet", "color_palette": ["#98D8C8", "#E8F8F5", "#B2EBF2"], "vibe": "Mint to Be"},
        ],
        "autumn": [
            {"top": "Camel Blazer + Mock Neck", "bottom": "Brown Leather-Look Trousers", "shoes": "Kitten Heel Boots", "accessory": "Gold Hoops", "color_palette": ["#C19A6B", "#5C3317", "#D4AF37"], "vibe": "Autumn Executive"},
        ],
    },
    "sporty": {
        "summer": [
            {"top": "Moisture-Wicking Tank", "bottom": "Athletic Shorts", "shoes": "Trail Running Shoes", "accessory": "Sports Cap", "color_palette": ["#00CED1", "#FF4500", "#FFFFFF"], "vibe": "Track Star"},
            {"top": "Sports Bra + Mesh Overshirt", "bottom": "Biker Shorts", "shoes": "Chunky Sneakers", "accessory": "Fanny Pack", "color_palette": ["#FF1493", "#00BFFF", "#FFFFFF"], "vibe": "Studio Sweat"},
        ],
        "winter": [
            {"top": "Thermal Zip-Up + Puffer Vest", "bottom": "Fleece Joggers", "shoes": "Insulated Sneakers", "accessory": "Beanie + Gloves Set", "color_palette": ["#1C1C1C", "#FF4500", "#C0C0C0"], "vibe": "Cold Weather Grind"},
            {"top": "Long-Sleeve Base Layer + Hoodie", "bottom": "Slim Joggers", "shoes": "High-Top Sneakers", "accessory": "Gym Duffle Bag", "color_palette": ["#2C3E50", "#3498DB", "#ECF0F1"], "vibe": "Winter Warrior"},
        ],
        "spring": [
            {"top": "Lightweight Windbreaker", "bottom": "Cargo Joggers", "shoes": "Colorful Sneakers", "accessory": "Baseball Cap", "color_palette": ["#00FA9A", "#FF6347", "#FFFFFF"], "vibe": "Spring Sprint"},
        ],
        "autumn": [
            {"top": "Pullover Hoodie", "bottom": "Tapered Track Pants", "shoes": "Retro Sneakers", "accessory": "Crossbody Sport Bag", "color_palette": ["#8B4513", "#FF8C00", "#2C2C2C"], "vibe": "Fall Training"},
        ],
    },
    "streetwear": {
        "summer": [
            {"top": "Graphic Oversized Tee", "bottom": "Baggy Cargo Shorts", "shoes": "Jordan 1s", "accessory": "Silver Chain", "color_palette": ["#2C2C2C", "#FF0000", "#FFFFFF"], "vibe": "Drop Day Ready"},
            {"top": "Basketball Jersey", "bottom": "Loose Denim Pants", "shoes": "Classic Dunks", "accessory": "Fitted Cap", "color_palette": ["#003366", "#FF6600", "#FFFFFF"], "vibe": "Court Culture"},
        ],
        "winter": [
            {"top": "Puffer Jacket (oversized) + Hoodie", "bottom": "Relaxed Cargo Pants", "shoes": "Timberland Boots", "accessory": "Knit Beanie", "color_palette": ["#2C2C2C", "#D4AF37", "#8B4513"], "vibe": "Street King"},
            {"top": "Varsity Jacket + Crew Neck", "bottom": "Baggy Jeans", "shoes": "New Balance 990s", "accessory": "Crossbody Bag", "color_palette": ["#800000", "#2C2C2C", "#FFFACD"], "vibe": "Campus Legend"},
        ],
        "spring": [
            {"top": "Tech Fleece Half-Zip", "bottom": "Slim Cargo Pants", "shoes": "Air Max 97s", "accessory": "Reflective Sunglasses", "color_palette": ["#808080", "#00FF7F", "#2C2C2C"], "vibe": "Techwear Lite"},
        ],
        "autumn": [
            {"top": "Sherpa Lined Denim Jacket + Thermal", "bottom": "Dark Washed Jeans", "shoes": "Suede Pumas", "accessory": "Vintage Backpack", "color_palette": ["#4682B4", "#2C2C2C", "#D2691E"], "vibe": "Thrift Legend"},
        ],
    },
}

STYLE_TIPS = {
    "casual": "Mix textures to add depth — try pairing woven fabrics with jersey knits for an effortless elevated look.",
    "formal": "A well-fitted blazer is your power move. Invest in one that hugs your shoulders perfectly.",
    "sporty": "Color-blocking your athletic wear creates a bold, intentional look — mix 2 contrasting tones.",
    "streetwear": "Proportions are everything in streetwear. Pair oversized tops with more structured bottoms (or vice versa).",
}

COLOR_ADVICE = {
    "warm": "You have warm undertones — earthy tones like terracotta, camel, olive, and warm whites will make your complexion glow.",
    "cool": "You have cool undertones — lean into blues, purples, emerald greens, and crisp whites for maximum vibrancy.",
    "neutral": "Lucky you — neutral undertones mean you can rock almost any color palette. Try bold jewel tones for a statement look.",
}


# ─── Routes ──────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/outfit', methods=['POST'])
def get_outfit():
    data = request.get_json()
    style = data.get('style', 'casual').lower()
    season = data.get('season', 'summer').lower()
    occasion = data.get('occasion', '')

    style_data = OUTFITS.get(style, OUTFITS['casual'])
    season_data = style_data.get(season, list(style_data.values())[0])
    outfit = random.choice(season_data)

    tip = STYLE_TIPS.get(style, "Express yourself — fashion is your canvas!")

    return jsonify({
        "success": True,
        "outfit": outfit,
        "style_tip": tip,
        "season": season,
        "style": style,
    })

@app.route('/api/color-advice', methods=['POST'])
def color_advice():
    data = request.get_json()
    undertone = data.get('undertone', 'neutral').lower()
    advice = COLOR_ADVICE.get(undertone, COLOR_ADVICE['neutral'])
    return jsonify({"success": True, "advice": advice})

@app.route('/api/styles', methods=['GET'])
def get_styles():
    return jsonify({
        "styles": list(OUTFITS.keys()),
        "seasons": ["summer", "winter", "spring", "autumn"]
    })

@app.route('/api/wardrobe-check', methods=['POST'])
def wardrobe_check():
    data = request.get_json()
    items = data.get('items', [])
    tips = [
        "Every wardrobe needs at least one great white tee — it anchors everything.",
        "A neutral sneaker (white or beige) can elevate almost any casual outfit.",
        "Invest in denim that fits perfectly — great jeans are worth it.",
        "A quality belt in brown and black covers 90% of formal needs.",
        "The blazer is the single most versatile item — works casual AND formal.",
        "Layer! A simple tee under an open button-down changes the whole game.",
        "Statement accessories cost less and make more impact than statement clothing.",
        "Monochromatic dressing (one color, different shades) always looks intentional and chic.",
    ]
    return jsonify({
        "success": True,
        "item_count": len(items),
        "tips": random.sample(tips, min(3, len(tips))),
        "message": f"You have {len(items)} items. Here are some tips to mix and match like a pro!"
    })


if __name__ == '__main__':
    print("\n✨ Virtual Outfit Stylist Backend is Running!")
    print("📍 Visit: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop\n")
    app.run(debug=True, port=5000)
