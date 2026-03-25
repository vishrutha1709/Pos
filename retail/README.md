# Retail Store Management System

A state-of-the-art, secure, full-stack Retail Store Management system built with Python Flask, Vanilla JS/CSS, and Supabase (PostgreSQL). 

## Features
- **Dashboard**: Real-time analytics, recent sales trends, low stock alerts, and pending purchase orders.
- **Inventory Management**: Create products, manage stock levels, receive automated low stock warnings.
- **Procurement**: Onboard suppliers, create purchase orders (POs), convert POs into active inventory.
- **Point of Sale (POS)**: Reactive Vanilla JS cart for processing customer checkouts and debiting inventory.
- **AI Chatbot Assistants**: Native floating AI Chat Widget designed to answer stock queries and navigate the platform (Powered by OpenAI).
- **Security First**: Prepared with CSRF protections, HTTPOnly secure cookies, CSP headers, rate-limiting against brute force, and bcrypt integration scaffolding.

## Tech Stack
- **Frontend:** HTML5, Vanilla JS, Custom Modern CSS (inspired by Tailwind but built from scratch without utilities).
- **Backend:** Python 3.x, Flask, Flask-WTF, Flask-Limiter.
- **Database:** Supabase (PostgreSQL) loaded with `supabase-py`.

## Quick Start Setup Instructions

### 1. Pre-requisites
- Python 3.8+
- A Supabase Project (https://supabase.com)
- (Optional) OpenAI API Key for Chatbot.

### 2. Database Initialization
Copy the full content from `database.sql` located in the root of the project.
Open your Supabase project -> SQL Editor -> Create a new query, paste the SQL, and Run to construct your schema (`products`, `inventory`, `suppliers`, `purchase_orders`, `sales`, etc.) along with appropriate Row Level Security (RLS) policies.

### 3. Environment Config
Rename the provided `.env.example` file to `.env`:
```
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=generate_a_secure_random_key
SUPABASE_URL=your_database_url_here
SUPABASE_KEY=your_service_role_or_anon_key_here
OPENAI_API_KEY=your_openai_key_here
```

### 4. Install Dependencies
Consider creating a Python virtual environment:
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```
Install required packages using pip:
```bash
pip install -r requirements.txt
```

### 5. Running the Application
Launch the Flask development server:
```bash
python app.py
```
Visit `http://localhost:5000` in your web browser.

---

### Security Implementations Validated
- **XSS Protection**: Complete Jinja2 autoescaping combined with Content Security Policies limiting `unsafe-inline` where unnecessary.
- **SQL Injection**: Complete parameterization via the native Supabase REST/PostgREST integrations.
- **Rate Limiting**: Application enforces strict limits (Default: 500/day, 100/hour) utilizing `Flask-Limiter` preventing DDoS/Brute configurations.
- **CSRF Tokens**: All native HTML forms encompass `<meta name="csrf-token" content="{{ csrf_token() }}">` for frontend authentication validation.
