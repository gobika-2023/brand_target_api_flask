from flask import Flask
from .database import init_db, db
from .schemas import ma
from .routes import register_routes

def create_app():
    app = Flask(__name__)

    init_db(app)
    ma.init_app(app)
    register_routes(app)

    with app.app_context():
        db.create_all()

    return app