from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from .models import expense_doc, CATEGORIES
from bson import ObjectId
from datetime import datetime
from collections import defaultdict

bp = Blueprint("main", __name__)

@bp.get("/")
def index():
    expenses = list(db.expenses.find().sort("date", -1))
    total = sum(e["amount"] for e in expenses)
    return render_template("index.html", expenses=expenses, total=total, categories=CATEGORIES)

@bp.get("/add")
def add_page():
    today = datetime.today().strftime("%Y-%m-%d")
    return render_template("add.html", categories=CATEGORIES, today=today)

@bp.post("/add")
def add_expense():
    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "0")
    category = request.form.get("category", "Other")
    note = request.form.get("note", "").strip()
    date_str = request.form.get("date", datetime.today().strftime("%Y-%m-%d"))
    if not title or not amount:
        flash("Title aur Amount zaroori hain!", "error")
        return redirect(url_for("main.add_page"))
    try:
        db.expenses.insert_one(expense_doc(title, amount, category, note, date_str))
        flash("Expense add ho gaya!", "success")
    except Exception as e:
        flash(f"Error: {str(e)}", "error")
    return redirect(url_for("main.index"))

@bp.post("/delete/<id>")
def delete_expense(id):
    db.expenses.delete_one({"_id": ObjectId(id)})
    flash("Expense delete ho gaya!", "success")
    return redirect(url_for("main.index"))

@bp.get("/analytics")
def analytics():
    expenses = list(db.expenses.find())
    by_category = defaultdict(float)
    by_month = defaultdict(float)
    for e in expenses:
        by_category[e["category"]] += e["amount"]
        by_month[e["date"].strftime("%b %Y")] += e["amount"]
    total = sum(e["amount"] for e in expenses)
    return render_template("analytics.html",
        by_category=dict(by_category),
        by_month=dict(by_month),
        total=total)