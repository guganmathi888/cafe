from flask import Flask, render_template

app = Flask(__name__)

CAFE = {
    "name": "Morrow Café",
    "tagline": "A little room for a slower morning.",
    "neighborhood": "Buckman, Portland",
    "address": "241 SE Belmont St, Portland, OR 97214",
    "phone": "+1 (503) 555-0148",
    "phone_link": "+15035550148",
    "hours": [
        ("Monday–Friday", "7:00 am – 4:00 pm"),
        ("Saturday–Sunday", "8:00 am – 4:00 pm"),
    ],
}

MENU = [
    {
        "name": "Coffee & tea",
        "note": "Thoughtfully sourced, dialed in daily.",
        "items": [
            {"name": "House espresso", "description": "Chocolate, orange, a little honey", "price": "$3.50"},
            {"name": "Flat white", "description": "Double espresso, silky steamed milk", "price": "$4.75"},
            {"name": "Maple oat latte", "description": "House maple, oat milk, cinnamon", "price": "$5.75"},
            {"name": "Slow pour-over", "description": "Rotating single-origin coffee", "price": "$5.50"},
            {"name": "Ceremonial matcha", "description": "Stone-ground green tea, your choice of milk", "price": "$5.75"},
        ],
    },
    {
        "name": "From the kitchen",
        "note": "Made here, with good things from nearby.",
        "items": [
            {"name": "Jammy egg toast", "description": "Country sourdough, whipped ricotta, chili crisp", "price": "$12"},
            {"name": "Morrow breakfast bun", "description": "Soft egg, sharp cheddar, herb mayo", "price": "$11"},
            {"name": "Market greens bowl", "description": "Grains, seasonal vegetables, lemon tahini", "price": "$15"},
            {"name": "Buttermilk pancakes", "description": "Warm berries, cultured butter, maple", "price": "$14"},
        ],
    },
    {
        "name": "Something sweet",
        "note": "The pastry case changes with the day.",
        "items": [
            {"name": "Cardamom morning bun", "description": "Flaky, sugared, baked before sunrise", "price": "$5"},
            {"name": "Olive oil cake", "description": "Citrus, soft crumb, just enough sweetness", "price": "$6"},
            {"name": "Chocolate chip cookie", "description": "Brown butter, dark chocolate, sea salt", "price": "$4"},
        ],
    },
]


@app.get("/")
def home():
    return render_template("index.html", cafe=CAFE, menu=MENU)


if __name__ == "__main__":
    app.run()
