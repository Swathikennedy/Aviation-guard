from datetime import datetime

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash as werkzeug_check_password_hash

db = SQLAlchemy()


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(30), nullable=False, default="operator")
    profile_photo = db.Column(db.String(255))
    phone_number = db.Column(db.String(30))
    security_score = db.Column(db.Integer, default=72)
    profile_updated_at = db.Column(db.DateTime)
    login_history = db.Column(db.String(1000))
    biometric_status = db.Column(db.String(30), default="not_enrolled")
    is_active_user = db.Column(db.Boolean, default=True)
    is_verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)

    def set_password(self, password: str):
        from app import bcrypt

        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password: str) -> bool:
        from app import bcrypt

        current_hash = (self.password_hash or "").strip()
        if not current_hash:
            return False

        # Native bcrypt hash path (Flask-Bcrypt format).
        if current_hash.startswith("$2a$") or current_hash.startswith("$2b$") or current_hash.startswith("$2y$"):
            try:
                return bcrypt.check_password_hash(current_hash, password)
            except ValueError:
                return False

        # Legacy Werkzeug hash path for existing database users.
        try:
            return werkzeug_check_password_hash(current_hash, password)
        except ValueError:
            return False

    def needs_password_rehash(self) -> bool:
        current_hash = (self.password_hash or "").strip()
        return not (
            current_hash.startswith("$2a$")
            or current_hash.startswith("$2b$")
            or current_hash.startswith("$2y$")
        )

    @property
    def is_active(self):
        return self.is_active_user

    @property
    def initials(self):
        parts = (self.name or self.email or "FG").replace("@", " ").split()
        return "".join(part[0].upper() for part in parts[:2]) or "FG"

    @property
    def profile_completion(self):
        fields = [
            self.name,
            self.email,
            self.phone_number,
            self.profile_photo,
            self.last_login,
            self.is_verified,
            self.security_score,
            self.biometric_status and self.biometric_status != "not_enrolled",
        ]
        return int((sum(1 for value in fields if value) / len(fields)) * 100)


class OTPCode(db.Model):
    __tablename__ = "otp_codes"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    email = db.Column(db.String(255), nullable=False, index=True)
    otp = db.Column(db.String(6), nullable=False)
    purpose = db.Column(db.String(30), nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    is_used = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class CrewDutyRecord(db.Model):
    __tablename__ = "crew_duty_records"

    id = db.Column(db.Integer, primary_key=True)
    crew_id = db.Column(db.String(50), nullable=False, index=True)
    flight_number = db.Column(db.String(50), nullable=False)
    duty_start_time = db.Column(db.DateTime, nullable=False)
    duty_end_time = db.Column(db.DateTime, nullable=False)
    total_duty_hours = db.Column(db.Float, nullable=False)
    rest_hours = db.Column(db.Float, nullable=False)
    duty_date = db.Column(db.Date, nullable=False, index=True)
    edit_frequency = db.Column(db.Integer, default=0)
    violation_count = db.Column(db.Integer, default=0)
    anomaly_score = db.Column(db.Float)
    is_anomaly = db.Column(db.Boolean, default=False)
    data_hash = db.Column(db.String(64), nullable=False)
    blockchain_tx_hash = db.Column(db.String(120))
    blockchain_status = db.Column(db.String(30), default="pending")
    risk_score = db.Column(db.Integer, default=0)
    risk_level = db.Column(db.String(20), default="Low")
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class BlockchainProof(db.Model):
    __tablename__ = "blockchain_proofs"

    id = db.Column(db.Integer, primary_key=True)
    record_id = db.Column(db.Integer, db.ForeignKey("crew_duty_records.id"), nullable=False, index=True)
    record_hash = db.Column(db.String(64), nullable=False)
    tx_hash = db.Column(db.String(120))
    block_number = db.Column(db.Integer)
    chain_timestamp = db.Column(db.String(60))
    status = db.Column(db.String(30), default="queued")
    message = db.Column(db.String(300))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class RuleViolation(db.Model):
    __tablename__ = "rule_violations"

    id = db.Column(db.Integer, primary_key=True)
    record_id = db.Column(db.Integer, db.ForeignKey("crew_duty_records.id"), nullable=False, index=True)
    rule_name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(255), nullable=False)
    severity = db.Column(db.Integer, default=20)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ModelTrainingRun(db.Model):
    __tablename__ = "model_training_runs"

    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    rows_count = db.Column(db.Integer, nullable=False)
    algorithm = db.Column(db.String(80), nullable=False)
    model_path = db.Column(db.String(255), nullable=False)
    metrics = db.Column(db.String(600))
    status = db.Column(db.String(30), default="completed")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ActivityLog(db.Model):
    __tablename__ = "activity_logs"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    action = db.Column(db.String(160), nullable=False)
    details = db.Column(db.String(600))
    ip_address = db.Column(db.String(80))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
