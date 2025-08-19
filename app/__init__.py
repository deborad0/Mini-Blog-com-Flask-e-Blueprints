from flask import Flask, current_app
from .main import main as main_bp
from .admin import admin as admin_bp
from .storage import load_posts  # se estiver usando CSV

def create_app():
    app = Flask(__name__)
    app.secret_key = 'secret'

    # Carrega posts do CSV
    app.posts = load_posts()

    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')

    return app
