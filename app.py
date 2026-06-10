from flask import Flask, render_template, request, redirect, url_for, send_file
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func
import pandas as pd

app = Flask(__name__)

# MySQL Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Suru%40911@localhost:3306/inventory_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Product Model
class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    supplier = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"<Product {self.product_name}>"


# Home Page
@app.route('/')
def home():
    products = Product.query.all()

    total_products = Product.query.count()

    total_quantity = db.session.query(
        func.sum(Product.quantity)
    ).scalar() or 0

    total_inventory_value = db.session.query(
        func.sum(Product.quantity * Product.price)
    ).scalar() or 0

    return render_template(
        'index.html',
        products=products,
        total_products=total_products,
        total_quantity=total_quantity,
        total_inventory_value=round(total_inventory_value, 2)
    )


# Add Product
@app.route('/add', methods=['GET', 'POST'])
def add_product():

    if request.method == 'POST':

        product = Product(
            product_name=request.form['name'],
            category=request.form['category'],
            quantity=int(request.form['quantity']),
            price=float(request.form['price']),
            supplier=request.form['supplier']
        )

        db.session.add(product)
        db.session.commit()

        return redirect(url_for('home'))

    return render_template('add_product.html')


# Update Product
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_product(id):

    product = Product.query.get_or_404(id)

    if request.method == 'POST':

        product.product_name = request.form['name']
        product.category = request.form['category']
        product.quantity = int(request.form['quantity'])
        product.price = float(request.form['price'])
        product.supplier = request.form['supplier']

        db.session.commit()

        return redirect(url_for('home'))

    return render_template(
        'update_product.html',
        product=product
    )


# Delete Product
@app.route('/delete/<int:id>')
def delete_product(id):

    product = Product.query.get_or_404(id)

    db.session.delete(product)
    db.session.commit()

    return redirect(url_for('home'))


# Search Product
@app.route('/search')
def search():

    keyword = request.args.get('keyword', '')

    products = Product.query.filter(
        Product.product_name.ilike(f'%{keyword}%')
    ).all()

    total_products = len(products)

    total_quantity = sum(
        product.quantity for product in products
    )

    total_inventory_value = sum(
        product.quantity * product.price
        for product in products
    )

    return render_template(
        'index.html',
        products=products,
        total_products=total_products,
        total_quantity=total_quantity,
        total_inventory_value=round(total_inventory_value, 2)
    )


# Export Inventory to Excel
@app.route('/export')
def export_excel():

    products = Product.query.all()

    data = []

    for product in products:
        data.append({
            "ID": product.id,
            "Product Name": product.product_name,
            "Category": product.category,
            "Quantity": product.quantity,
            "Price": product.price,
            "Supplier": product.supplier
        })

    df = pd.DataFrame(data)

    filename = "inventory_report.xlsx"

    df.to_excel(filename, index=False)

    return send_file(
        filename,
        as_attachment=True
    )


# Create Tables Automatically
with app.app_context():
    db.create_all()


# Run Application
if __name__ == '__main__':
    app.run(debug=True)