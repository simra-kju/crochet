# 🧶 Loop & Stitch Co. — Crochet Shop Website

A professional multi-page crochet shop website built with **Flask (Python)** backend and **HTML/CSS** frontend.

---

## 📁 Project Structure

```
crochet_shop/
├── app.py                    ← Flask backend (all routes & logic)
├── requirements.txt
├── data/                     ← Auto-created JSON "database"
│   ├── orders.json
│   └── products.json
├── templates/
│   ├── base.html             ← Shared layout (nav + footer)
│   ├── index.html            ← Homepage
│   ├── shop.html             ← Shop / product listing
│   ├── about.html            ← About page
│   ├── contact.html          ← Contact + Order form
│   ├── admin_login.html      ← Admin login
│   └── admin.html            ← Admin dashboard
└── static/
    ├── css/
    │   └── style.css
    └── images/               ← Add your product photos here
        ├── hero.jpg
        ├── about.jpg
        ├── product1.jpg
        ├── product2.jpg
        ├── product3.jpg
        ├── product4.jpg
        ├── product5.jpg
        └── product6.jpg
```

---

## 🚀 Setup & Run (VS Code)

### 1. Open the folder in VS Code
```
File → Open Folder → select crochet_shop/
```

### 2. Create a virtual environment
```bash
python -m venv venv
```

### 3. Activate it
- **Windows:** `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the app
```bash
python app.py
```

### 6. Open in browser
```
http://127.0.0.1:5000
```

---

## 🔐 Admin Login

URL: `http://127.0.0.1:5000/admin/login`

| Field    | Value       |
|----------|-------------|
| Username | `admin`     |
| Password | `loop@1234` |

**Admin features:**
- View all customer orders
- Counter for Pending / Completed / Total orders
- Filter by status
- Mark orders as Completed ✓
- Delete orders 🗑

---

## 🖼️ Adding Product Images

Place your product photos inside `static/images/` with these names:
- `hero.jpg` — Hero section image
- `about.jpg` — About page founder photo
- `product1.jpg` through `product6.jpg` — Product photos

Images show a numbered placeholder if the file is missing, so the site works without photos too.

---

## 📍 Shop Locations (pre-configured)

1. **Jayanagar Studio** — 12, Artisan Lane, 4th Block, Bengaluru 560041
2. **Koramangala Market** — Shop No. 8, Crafts Market, Bengaluru 560034

---

## ✏️ Customisation

| What to change | Where |
|---|---|
| Admin password | `app.py` → `ADMIN_PASSWORD` |
| Shop products | `app.py` → `get_products()` default list |
| Shop name / bio | `templates/about.html` |
| Locations | `templates/about.html` + `templates/index.html` |
| Colours | `static/css/style.css` → `:root` variables |
