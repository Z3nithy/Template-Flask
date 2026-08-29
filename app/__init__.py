from flask import Flask


from .config import Config
from .extensions import (
    db,
    migrate,
    login_manager,
    csrf,
    cors
)


def create_app(config_class=Config):

    app = Flask(__name__)

    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)
    cors.init_app(app)

    login_manager.login_view = "auth.login"

    from .models import Usuario

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(
            Usuario,
            int(user_id)
        )

    from .routes.main import main_bp
    from .routes.auth import auth_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)

    return app