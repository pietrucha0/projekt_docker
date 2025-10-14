from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
import os

db = SQLAlchemy()
ma = Marshmallow()

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL', app.config['SQLALCHEMY_DATABASE_URI']
    )

    db.init_app(app)
    ma.init_app(app)

    from .routes import bp as tasks_bp
    app.register_blueprint(tasks_bp, url_prefix='/api')

    return app
