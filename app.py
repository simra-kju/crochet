from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import json
import os
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'loopandstitch_secret_2024')

# ── Data file paths ──────────────────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

ORDERS_FILE  = os.path.join(DATA_DIR, 'orders.json')
PRODUCTS_FILE = os.path.join(DATA_DIR, 'products.json')

# ── Helpers ──────────────────────────────────────────────────────────────────
def load_json(path, default):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default

def save_json(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)

def get_orders():
    return load_json(ORDERS_FILE, [])

def save_orders(orders):
    save_json(ORDERS_FILE, orders)

def get_products():
    default = [
        {"id": 1, "name": "Poppy",          "price": 2800, "category": "Blankets",    "image": "product1.jpg",  "description": "Warm merino wool granny-square throw in vibrant poppy hues.", "available": True},
        {"id": 2, "name": "Hibiscus",       "price": 1500, "category": "Bags",        "image": "product2.jpg",  "description": "Sturdy cotton tote inspired by the bold hibiscus bloom.", "available": True},
        {"id": 3, "name": "Pansy",          "price": 950,  "category": "Amigurumi",   "image": "product3.jpg",  "description": "Delicate hand-crocheted piece inspired by the gentle pansy flower.", "available": True},
        {"id": 4, "name": "Crape Myrtle",   "price": 750,  "category": "Accessories", "image": "product4.jpg",  "description": "Chunky crocheted accessory in soft crape myrtle blossom tones.", "available": True},
        {"id": 5, "name": "Radiant Roses",  "price": 1800, "category": "Home Décor",  "image": "product5.jpg",  "description": "Elegant home décor piece in warm, radiant rose shades.", "available": True},
        {"id": 6, "name": "Radiant Roses",  "price": 600,  "category": "Home Décor",  "image": "product6.jpg",  "description": "A complementary rose-inspired piece, perfect as a set or standalone gift.", "available": True},
    ]
    return load_json(PRODUCTS_FILE, default)

# ── Auth decorator ────────────────────────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

# ── Public routes ─────────────────────────────────────────────────────────────
@app.route('/')
def index():
    products = get_products()
    return render_template('index.html', products=products)

@app.route('/shop')
def shop():
    products = get_products()
    return render_template('shop.html', products=products)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/order', methods=['POST'])
def order():
    data = request.form
    orders = get_orders()
    new_order = {
        'id': len(orders) + 1,
        'name': data.get('name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'product': data.get('product'),
        'message': data.get('message', ''),
        'status': 'pending',
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M'),
    }
    orders.append(new_order)
    save_orders(orders)
    flash('Your order has been received! We\'ll contact you soon. 🧶', 'success')
    return redirect(url_for('contact'))

# ── Admin routes ───────────────────────────────────────────────────────────────
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'loop@1234'

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form.get('username') == ADMIN_USERNAME and \
           request.form.get('password') == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        flash('Invalid credentials. Try again.', 'error')
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin_login'))

@app.route('/admin')
@login_required
def admin_dashboard():
    orders = get_orders()
    pending   = sum(1 for o in orders if o['status'] == 'pending')
    completed = sum(1 for o in orders if o['status'] == 'completed')
    return render_template('admin.html', orders=orders, pending=pending, completed=completed)

@app.route('/admin/order/<int:order_id>/complete', methods=['POST'])
@login_required
def complete_order(order_id):
    orders = get_orders()
    for o in orders:
        if o['id'] == order_id:
            o['status'] = 'completed'
    save_orders(orders)
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/order/<int:order_id>/delete', methods=['POST'])
@login_required
def delete_order(order_id):
    orders = get_orders()
    orders = [o for o in orders if o['id'] != order_id]
    save_orders(orders)
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
