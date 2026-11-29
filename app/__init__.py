
from flask import Flask

from config import Config
from .database import db


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    from .routes.auth import auth_bp
    from .routes.profile import profile_bp
    from .routes.career import career_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(profile_bp, url_prefix="/profile")   
    app.register_blueprint(career_bp, url_prefix="/career")

    # Import models before creating database tables
    from . import models

    with app.app_context():
        db.create_all()

    @app.route("/health")
    def health_check():
        return {
            "status": "healthy",
            "application": "PathPilot"
        }

    return app
