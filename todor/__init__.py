import traceback

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

from todor import todo, auth

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    app.config.from_mapping(
        DEBUG=True,
        SECRET_KEY="dev",
        SQLALCHEMY_DATABASE_URI="postgresql+psycopg2://postgres:postgres@localhost:5432/todolisttask",
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )

    db.init_app(app)

    # Registro de blueprints
    app.register_blueprint(todo.bp)
    app.register_blueprint(auth.bp)

    @app.route("/")
    def index():
        return render_template("index.html")

# Creación de las tablas en la base de datos
    with app.app_context():
        try:
            from todor.models import User, Todo
            db.create_all()
        except Exception as e:
            print("ERROR EN db.create_all():")
            traceback.print_exc()

    return app
