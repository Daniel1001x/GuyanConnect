from flask import Flask, render_template, redirect, url_for, session, request, jsonify

app = Flask(__name__)
app.secret_key = "guyanconnect_secret_key"

# -----------------------------
# CATEGORIES & PRODUCTS
# -----------------------------
categories = [
    "Electronics", "Clothing", "Books", "Toys", "Home",
    "Sports", "Beauty", "Grocery", "Automotive",
    "Jewelry", "Health", "Office Supplies", "Footwear",
    "Baby Products", "Pet Supplies"
]

category_items = {
    "Electronics": [
        "Laptop", "Smartphone", "Wireless Headphones", "Smartwatch", "Tablet",
        "Camera", "Bluetooth Speaker", "External Hard Drive", "Monitor", "Keyboard",
        "Mouse", "Drone", "Gaming Console", "Portable Charger", "VR Headset"
    ],
    "Clothing": [
        "T-Shirt", "Jeans", "Jacket", "Sweater", "Dress",
        "Shorts", "Hoodie", "Skirt", "Blouse", "Polo Shirt",
        "Socks", "Scarf", "Belt", "Cap", "Gloves"
    ],
    "Books": [
        "Mystery Novel", "Science Fiction Book", "Cookbook", "Travel Guide", "Biography",
        "Self-Help Book", "History Book", "Children's Storybook", "Graphic Novel", "Poetry Collection",
        "Fantasy Book", "Thriller Novel", "Comic Book", "Romance Novel", "Science Textbook"
    ],
    "Toys": [
        "LEGO Set", "Action Figure", "Doll", "Puzzle", "Board Game",
        "Remote Control Car", "Stuffed Animal", "Toy Train", "Building Blocks", "Yo-Yo",
        "Rubik's Cube", "Play-Doh Set", "Water Gun", "Toy Drum", "Kite"
    ],
    "Home": [
        "Blender", "Microwave", "Vacuum Cleaner", "Air Purifier", "Coffee Maker",
        "Rice Cooker", "Desk Lamp", "Bookshelf", "Wall Clock", "Curtains",
        "Rug", "Table Lamp", "Sofa Cushion", "Electric Kettle", "Toaster"
    ],
    # Add more categories/items as needed
}

# Generate products list
products = []
product_id = 1
for category, items in category_items.items():
    for name in items:
        products.append({
            "id": product_id,
            "name": name,
            "category": category,
            "price": round(10 + product_id * 2.5, 2),
            "image": f"{category.lower().replace(' ', '_')}_{name.lower().replace(' ', '_')}.jpg"
        })
        product_id += 1

# -----------------------------
# LIVE SEARCH
# -----------------------------
@app.route("/search")
def live_search():
    query = request.args.get("q", "").lower()
    matches = []
    if query:
        matches = [
            {"id": p["id"], "name": p["name"], "price": p["price"], "image": p["image"]}
            for p in products if query in p["name"].lower()
        ]
    return jsonify(matches)

# -----------------------------
# HOME PAGE
# -----------------------------
@app.route("/")
def home():
    # Optionally show featured products (first 8 for example)
    featured = products[:8]
    return render_template("index.html", products=featured, categories=categories)

# -----------------------------
# PRODUCTS PAGE
# -----------------------------
@app.route("/products")
def products_page():
    category = request.args.get("category")
    search_query = request.args.get("search")

    filtered_products = products

    if category:
        filtered_products = [p for p in filtered_products if p["category"].lower() == category.lower()]
    if search_query:
        filtered_products = [p for p in filtered_products if search_query.lower() in p["name"].lower()]

    return render_template("products.html", products=filtered_products, categories=categories)

# -----------------------------
# CART MANAGEMENT
# -----------------------------
@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    if "cart" not in session:
        session["cart"] = []
    session["cart"].append(product_id)
    session.modified = True
    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    cart_items = []
    total = 0
    if "cart" in session:
        for item_id in session["cart"]:
            for product in products:
                if product["id"] == item_id:
                    cart_items.append(product)
                    total += product["price"]
    return render_template("cart.html", cart_items=cart_items, total=total)

@app.route("/clear-cart")
def clear_cart():
    session.pop("cart", None)
    return redirect(url_for("cart"))

# -----------------------------
# CHECKOUT
# -----------------------------
@app.route("/checkout")
def checkout():
    cart_items = []
    total = 0
    if "cart" in session:
        for item_id in session["cart"]:
            for product in products:
                if product["id"] == item_id:
                    cart_items.append(product)
                    total += product["price"]
    return render_template("checkout.html", cart_items=cart_items, total=total)

# -----------------------------
# STATIC PAGES
# -----------------------------
@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)

