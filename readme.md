# sbsc_project

My Sbsc assesment project

---

## Installation

Follow these steps to set up the project locally.

### Prerequisites
- **Python 3.11+** (the project uses a virtual environment configured for Python 3.12 in this workspace)
- **Git**
- (Optional) virtualenv or venv

### 1. Clone the repository

```bash
git clone <repository-url>
cd sbsc_project
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Database setup

Run migrations to create/update database tables:

```bash
python manage.py migrate
```

To populate the database with example orders (for testing/demo):

```bash
python manage.py populate_orders
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/api/rule-check/
```

