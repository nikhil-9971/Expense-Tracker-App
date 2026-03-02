# 💰 Expense Tracker

A lightweight personal finance tracker built with **Python Flask** and **MongoDB**.
Track your daily expenses, filter by category, and visualize spending patterns.

---

## Tech Stack

| Layer     | Technology               |
|-----------|--------------------------|
| Backend   | Python 3.12, Flask 3.0   |
| Database  | MongoDB 7                |
| Frontend  | Jinja2, Vanilla CSS/JS   |
| Server    | Gunicorn (production)    |

---

## Prerequisites

- Python 3.10+
- MongoDB running locally **or** a MongoDB Atlas URI
- `pip` package manager

---

## Local Development Setup

### 1. Clone / Download
```bash
git clone https://github.com/youruser/expense-tracker.git
cd expense-tracker
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Linux/macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
cp .env.example .env
```

Edit `.env`:
```env
MONGO_URI=mongodb://localhost:27017/expensedb
SECRET_KEY=pick-any-random-string
```

### 5. Start MongoDB (if running locally)
```bash
# macOS (Homebrew)
brew services start mongodb-community

# Linux (systemd)
sudo systemctl start mongod

# Windows
net start MongoDB
```

### 6. Run the App
```bash
python run.py
```

Open: [http://localhost:5000](http://localhost:5000)

---

## Project Structure
```
expense-tracker/
├── app/
│   ├── __init__.py          # App factory, MongoDB init
│   ├── models.py            # Document schema helpers
│   ├── routes.py            # All URL routes
│   ├── templates/
│   │   ├── base.html        # Shared layout + nav
│   │   ├── index.html       # Expenses list
│   │   ├── add.html         # Add expense form
│   │   └── analytics.html   # Charts page
│   └── static/css/
│       └── style.css        # All styling
├── run.py                   # Entry point
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variable template
└── README.md
```

---

## Environment Variables

| Variable    | Required | Default                              | Description                        |
|-------------|----------|--------------------------------------|------------------------------------|
| `MONGO_URI` | Yes      | `mongodb://localhost:27017/expensedb`| Full MongoDB connection string     |
| `SECRET_KEY`| Yes      | `dev-secret-key`                     | Flask session secret (change this!)|

---

## API / Routes

| Method | Path             | Description             |
|--------|------------------|-------------------------|
| GET    | `/`              | List all expenses       |
| GET    | `/add`           | Show add expense form   |
| POST   | `/add`           | Submit new expense      |
| POST   | `/delete/<id>`   | Delete an expense       |
| GET    | `/analytics`     | Show analytics page     |

---

## Dockerization (Your Task)

This app is ready to be containerized. Here's what you'll need:

**Dockerfile hints:**
- Base image: `python:3.12-alpine`
- Install: `requirements.txt`
- Run with: `gunicorn --bind 0.0.0.0:5000 run:app`
- Use a **non-root user**
- Consider **multi-stage build** to keep image small

**docker-compose.yml hints:**
- Services needed: `app` + `mongo`
- MongoDB image: `mongo:7-jammy`
- Connect app to mongo using service name (`mongo`) in `MONGO_URI`
- Add a **healthcheck** on mongo
- Use a **named volume** for MongoDB data persistence
- Use a **custom network**
- Load secrets from `.env` file

**Environment for Docker:**
```env
MONGO_URI=mongodb://mongouser:mongopass@mongo:27017/expensedb?authSource=admin
SECRET_KEY=your-secret
MONGO_INITDB_ROOT_USERNAME=mongouser
MONGO_INITDB_ROOT_PASSWORD=mongopass
```

---

## Contributing

1. Fork the repo
2. Create your branch: `git checkout -b feature/my-feature`
3. Commit: `git commit -m "Add my feature"`
4. Push: `git push origin feature/my-feature`
5. Open a Pull Request

---

## License

MIT © 2025 Nikhil Trivedi