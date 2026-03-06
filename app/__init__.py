import os

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from config import config

db = SQLAlchemy()


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "default")

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config[config_name])

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)

    from app.routes.main import main_bp
    from app.routes.prompts import prompts_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(prompts_bp)

    with app.app_context():
        db.create_all()

    return app
