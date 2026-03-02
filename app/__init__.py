from flask import Flask
from pymongo import MongoClient
import os

client = None
db = None

def create_app():
    global client, db

    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key")

    mongo_user = os.environ.get("MONGO_USER")
    mongo_pass = os.environ.get("MONGO_PASS")
    mongo_host = os.environ.get("MONGO_HOST", "mongo")
    mongo_db   = os.environ.get("MONGO_DB", "expensedb")

    print(f">>> Connecting: user={mongo_user} host={mongo_host} db={mongo_db}")

    uri = f"mongodb://{mongo_user}:{mongo_pass}@{mongo_host}:27017/{mongo_db}?authSource=admin"
    client = MongoClient(uri)
    db = client[mongo_db]

    from .routes import bp
    app.register_blueprint(bp)

    return app