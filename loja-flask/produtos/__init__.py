from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from produtos.extensao import bcrypt, login_manager

db = SQLAlchemy()


def create_app():
    
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///produtos.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'ff7fd1b74b95c31e485f'
    
    db.init_app(app)
    
    bcrypt.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message = 'Por Favor realize o login'
    login_manager.login_message_category = 'info'

    with app.app_context():
        from produtos import routes  # Importa rotas
        db.create_all()  # Cria as tabelas

    return app
