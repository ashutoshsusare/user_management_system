from flask import Flask
from config import Config

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = Config.SECRET_KEY

    from app.routes.user_routes import user_bp
    app.register_blueprint(user_bp)

    return app
