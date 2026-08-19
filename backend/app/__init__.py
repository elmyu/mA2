from flask import Flask
from flask_cors import CORS
from backend.app.models import db
from backend.app.routes import api_bp
from backend.app.services import build_demo_data


def create_app():
    app = Flask(__name__)
    app.config.from_object('backend.config.Config')
    CORS(app, resources={r'/api/*': {'origins': '*'}})
    db.init_app(app)
    app.register_blueprint(api_bp)
    with app.app_context():
        db.create_all()
        build_demo_data()
    return app
