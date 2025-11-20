from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_restx import Api
from .config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ✅ Enable CORS for frontend-backend communication
    CORS(app, supports_credentials=True)

    # ✅ Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # ✅ Swagger API setup
    api = Api(
        app,
        doc='/docs',  # Swagger UI available at /docs
        title='Internship Notes API',
        description='JWT Authentication, Profile, and Notes CRUD',
        version='1.0'
    )

    # ✅ Register API namespaces
    from app.routes.auth import api as auth_ns
    from app.routes.notes import api as notes_ns
    api.add_namespace(auth_ns, path='/api/auth')
    api.add_namespace(notes_ns, path='/api/notes')

    return app