# 📦 Inventory Management System

A modern, full-stack Inventory Management System built with **Python, Flask, MySQL, SQLAlchemy, Pandas, and Bootstrap**.

This application helps businesses efficiently manage inventory, track stock levels, maintain supplier information, and generate Excel reports for inventory analysis.

---

## 🚀 Project Overview

Managing inventory manually can lead to stock inconsistencies, data errors, and inefficient reporting. This system provides a centralized platform for managing products and monitoring inventory in real time.

The application supports complete product lifecycle management, including adding, updating, deleting, searching, and exporting inventory records.

---

## ✨ Features

### Inventory Management
- Add new products
- Update existing products
- Delete products
- Search products by name
- View all inventory records

### Dashboard Analytics
- Total Products
- Total Quantity in Stock
- Total Inventory Value

### Inventory Monitoring
- Low Stock Alert (quantity below threshold)
- Product categorization
- Supplier tracking

### Reporting
- Export inventory data to Excel (.xlsx)
- Download inventory reports instantly

### User Interface
- Modern responsive dashboard
- Mobile-friendly design
- Interactive tables
- Clean and professional UI

---

## 🛠️ Technology Stack

### Frontend
- HTML5
- CSS3
- Bootstrap 5

### Backend
- Python
- Flask

### Database
- MySQL
- SQLAlchemy ORM

### Data Processing
- Pandas
- OpenPyXL

### Development Tools
- VS Code
- Git
- GitHub

---

## 📂 Project Structure

```text
Inventory_Management_System/
│
├── app.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── add_product.html
│   └── update_product.html
│
├── screenshots/
│   ├── dashboard.png
│   ├── add-product.png
│   ├── update-product.png
│   ├── search-product.png
│   └── export-excel.png
│
├── requirements.txt
│
└── README.md
```

---

## 📸 Application Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Add Product

![Add Product](screenshots/add-product.png)

### Update Product

![Update Product](screenshots/update-product.png)

### Search Product

![Search Product](screenshots/search-product.png)

### Export Inventory Report

![Export Excel](screenshots/export-excel.png)

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/digi2025new/Inventory_Management_System.git
```

```bash
cd Inventory_Management_System
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create MySQL Database

```sql
CREATE DATABASE inventory_db;
```

---

### 5. Update Database Credentials

Open `app.py` and update:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://USERNAME:PASSWORD@localhost:3306/inventory_db'
```

---

### 6. Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 📊 Database Design

### Products Table

| Column | Data Type |
|----------|----------|
| id | INT |
| product_name | VARCHAR(100) |
| category | VARCHAR(100) |
| quantity | INT |
| price | FLOAT |
| supplier | VARCHAR(100) |

---

## 🎯 Key Functionalities

- CRUD Operations
- Database Integration
- Inventory Analytics
- Search Functionality
- Excel Report Generation
- Responsive Dashboard
- Low Stock Monitoring

---

## 📈 Future Enhancements

- User Authentication & Authorization
- Barcode Scanner Integration
- Sales Tracking Module
- Purchase Order Management
- Inventory Forecasting
- Email Notifications
- Cloud Deployment

---

## 💡 Skills Demonstrated

This project demonstrates:

- Python Programming
- Flask Development
- SQL & Database Design
- SQLAlchemy ORM
- Data Analysis with Pandas
- Responsive Web Development
- CRUD Operations
- Excel Report Automation
- Git & GitHub

---

## 👨‍💻 Author

### Suraj Golambade

- GitHub: https://github.com/digi2025new
- LinkedIn: https://linkedin.com/in/suraj-golambade-836a15211

---

## ⭐ If you found this project useful

Give it a star on GitHub and feel free to contribute or suggest improvements.