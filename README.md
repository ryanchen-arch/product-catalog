# Django Product Catalog

## Overview

This project is a Django-based product catalog application that allows users to search and filter products using categories and tags. SQLite is used as the default database.

---

# Features

* Products belong to a single category
* Products can have multiple tags
* Categories and tags are managed through Django Admin

Users can:

* Search products by name or description
* Filter products by category
* Filter products by tags (When multiple tags are selected, only products containing all selected tags are returned)
* Combine search and filter options together

---

# Setup Instructions

## 1. Clone the Repository

```bash
git clone https://github.com/ryanchen-arch/product-catalog.git
cd product-catalog
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 5. Access Existing Admin Account

A preconfigured admin account is included for testing purposes.

### Admin Credentials

```text
Username: ryanc
Password: productcatalog
```

Open Django Admin:

```text
http://127.0.0.1:8000/admin/
```

---

## 6. Start the Development Server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

---


