import random

fashion_data = {
    "formal": {
        "confident": [
            "Black Blazer + White Shirt + Formal Trousers + Leather Shoes",
            "Navy Suit + Silk Tie + Oxford Shoes"
        ],
        "professional": [
            "Grey Suit + Blue Shirt + Brown Shoes"
        ]
    },
    "casual": {
        "happy": [
            "Floral Top + Blue Jeans + Sneakers",
            "Pastel Kurti + Leggings + Flats"
        ],
        "cool": [
            "Oversized T-Shirt + Cargo Pants + Sneakers"
        ]
    },
    "festive": {
        "celebration": [
            "Red Saree + Gold Jewelry + Heels",
            "Designer Lehenga + Statement Earrings"
        ]
    }
}

def generate_outfit(occasion, mood, budget, weather):
    try:
        outfits = fashion_data[occasion.lower()][mood.lower()]
        return random.choice(outfits)
    except:
        return "Classic Black Outfit with Minimal Accessories"
