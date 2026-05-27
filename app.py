import os
from flask import Flask, session
from flask_socketio import SocketIO

from dotenv import load_dotenv
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
from flask_wtf.csrf import CSRFProtect
from authlib.integrations.flask_client import OAuth
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from config import Config
from models import User, db

# ================= LOAD ENV =================
load_dotenv()

# ================= GLOBAL EXTENSIONS =================
socketio = SocketIO(cors_allowed_origins="*", async_mode="threading")  # ✅ avoids eventlet issue
oauth = OAuth()

csrf = CSRFProtect()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
mail = Mail()
bcrypt = Bcrypt()


# ================= CREATE APP =================
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.oauth = oauth

    # ENV CONFIG
    app.config["GOOGLE_CLIENT_ID"] = os.getenv("GOOGLE_CLIENT_ID")
    app.config["GOOGLE_CLIENT_SECRET"] = os.getenv("GOOGLE_CLIENT_SECRET")

    print("Google Client ID:", app.config["GOOGLE_CLIENT_ID"])

    # INIT EXTENSIONS
    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    bcrypt.init_app(app)
    oauth.init_app(app)
    socketio.init_app(app)   # ✅ real-time enabled

    # ================= OAUTH =================
    oauth.register(
        name="google",
        client_id=app.config["GOOGLE_CLIENT_ID"],
        client_secret=app.config["GOOGLE_CLIENT_SECRET"],
        server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
        client_kwargs={"scope": "openid email profile"},
    )

    # ================= ROUTES =================
    from routes.auth import auth_bp
    from routes.api import api_bp
    from routes.dashboard import dashboard_bp
    from routes.duty import duty_bp
    from routes.audit import audit_bp
    from routes.ml import ml_bp
    from routes.ml_api import ml_api_bp
    from routes.blockchain_api import blockchain_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(duty_bp)
    app.register_blueprint(audit_bp)
    app.register_blueprint(ml_bp)
    app.register_blueprint(ml_api_bp)
    app.register_blueprint(blockchain_bp)

    # ================= ML INIT =================
    from utils.ml_service import warmup_models
    from ml_init import ensure_ml_models

    with app.app_context():
        db.create_all()
        ensure_profile_columns()
        print("Initializing ML models...")
        ensure_ml_models()
        warmup_models()

    # ================= SESSION =================
    @app.before_request
    def enforce_session_policy():
        session.permanent = True

    # ================= GLOBAL TEMPLATE =================
    @app.context_processor
    def inject_globals():
        return {
            "tx_explorer_base": app.config.get("TX_EXPLORER_BASE", "")
        }

    return app


def ensure_profile_columns():
    """Backfill new profile columns for existing SQLite project databases."""
    if not str(db.engine.url).startswith("sqlite"):
        return

    columns = {row[1] for row in db.session.execute(text("PRAGMA table_info(users)")).fetchall()}
    additions = {
        "profile_photo": "VARCHAR(255)",
        "phone_number": "VARCHAR(30)",
        "security_score": "INTEGER DEFAULT 72",
        "profile_updated_at": "DATETIME",
        "login_history": "VARCHAR(1000)",
        "biometric_status": "VARCHAR(30) DEFAULT 'not_enrolled'",
    }

    for name, definition in additions.items():
        if name not in columns:
            try:
                db.session.execute(text(f"ALTER TABLE users ADD COLUMN {name} {definition}"))
                db.session.commit()
            except OperationalError as exc:
                db.session.rollback()
                if "duplicate column name" not in str(exc).lower():
                    raise
    db.session.commit()


# ================= LOGIN =================
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ================= RUN =================
app = create_app()

if __name__ == "__main__":
    socketio.run(app, host="127.0.0.1", port=5000, debug=True, use_reloader=False, allow_unsafe_werkzeug=True)
