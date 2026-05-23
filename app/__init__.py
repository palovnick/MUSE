from flask import Flask, Blueprint
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from config import Config

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

bp = Blueprint('main', __name__, template_folder='templates')

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    app.config['MAX_CONTENT_LENGTH'] = Config.MAX_CONTENT_LENGTH

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    login_manager.login_view = 'main.signin'
    login_manager.login_message_category = 'info'

    from .models.profile_model import ProfileDB
    from .models.logins_model import LoginsDB
    from .models.posts_model import Posts

    app.register_blueprint(bp)

    @login_manager.user_loader
    def load_user(user_id):
        return LoginsDB.query.get(int(user_id))

    @app.cli.command()
    def init_db():
        with app.app_context():
            db.create_all()
        print('База данных создана')

    return app

from .routes import (editprofile, index, newpost, posts, signin, signup, error404,error401, error403, error500,
                     redactpost, logout, post, about, username)

app = create_app()