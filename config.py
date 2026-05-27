import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'instance' / 'fdtl.db'}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "")
    GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "")
    MAIL_USERNAME = os.getenv("MAIL_USERNAME", "")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD", "")

    ETH_RPC_URL = os.getenv("ETH_RPC_URL", "http://127.0.0.1:7545")
    ETH_CONTRACT_ADDRESS = os.getenv("ETH_CONTRACT_ADDRESS", "")
    ETH_ACCOUNT = os.getenv("ETH_ACCOUNT", "")
    ETH_PRIVATE_KEY = os.getenv("ETH_PRIVATE_KEY", "")
    CHAIN_ID = int(os.getenv("CHAIN_ID", "1337"))
    CONTRACT_ABI_PATH = os.getenv("CONTRACT_ABI_PATH", str(BASE_DIR / "contracts" / "FDTLIntegrity.abi.json"))

    MODEL_PATH = str(BASE_DIR / "data" / "model.pkl")
    DATASET_PATH = str(BASE_DIR / "data" / "dataset.csv")
    KEY_DIR = str(BASE_DIR / "instance" / "keys")
    OTP_EXPIRY_MINUTES = int(os.getenv("OTP_EXPIRY_MINUTES", "10"))
    SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    ENABLE_EMAIL_ALERTS = os.getenv("ENABLE_EMAIL_ALERTS", "true").lower() == "true"
    DEMO_OTP_BYPASS = os.getenv("DEMO_OTP_BYPASS", "false").lower() == "true"
    SESSION_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_HTTPONLY = True

