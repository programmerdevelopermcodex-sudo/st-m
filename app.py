from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# بيانات المنتجات
products = [
    {'id': 1, 'name': 'منتج 1', 'price': 100},
    {'id': 2, 'name': 'منتج 2', 'price': 150},
    {'id': 3, 'name': 'منتج 3', 'price': 200},
]

@app.route('/')
def home():
    return render_template('home.html', products=products)

@app.route('/products')
def products_page():
    return render_template('products.html', products=products)

@app.route('/cart')
def cart():
    cart_items = session.get('cart', [])
    total = sum(item['price'] for item in cart_items)
    return render_template('cart.html', cart=cart_items, total=total)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        cart = session.get('cart', [])
        cart.append(product)
        session['cart'] = cart
    return redirect(url_for('cart'))

if __name__ == '__main__':
    app.run(debug=True)
