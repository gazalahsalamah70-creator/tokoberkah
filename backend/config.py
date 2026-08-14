"""Application Configuration"""

import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

# Base Configuration
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

class Config:
    """Base Configuration"""
    
    # Telegram
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    TELEGRAM_ADMIN_ID = os.getenv("TELEGRAM_ADMIN_ID", "0")
    
    # API
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", "8000"))
    API_DEBUG = os.getenv("API_DEBUG", "False").lower() == "true"
    
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR}/tokoberkah.db")
    
    # Shopee
    SHOPEE_API_BASE_URL = os.getenv("SHOPEE_API_BASE_URL", "https://shopee.co.id/api")
    SHOPEE_CHECKOUT_URL = "https://shopee.co.id/checkout"
    
    # Snif API
    SNIF_API_KEY = os.getenv("SNIF_API_KEY")
    SNIF_API_SECRET = os.getenv("SNIF_API_SECRET")
    SNIF_API_BASE_URL = os.getenv("SNIF_API_BASE_URL", "https://api.snif.io")
    
    # Browser
    BROWSER_HEADLESS = os.getenv("BROWSER_HEADLESS", "True").lower() == "true"
    BROWSER_TIMEOUT = int(os.getenv("BROWSER_TIMEOUT", "30"))
    BROWSER_IMPLICIT_WAIT = int(os.getenv("BROWSER_IMPLICIT_WAIT", "10"))
    
    # Auto Checkout
    AUTO_CHECKOUT_ENABLED = os.getenv("AUTO_CHECKOUT_ENABLED", "True").lower() == "true"
    CHECKOUT_RETRY_COUNT = int(os.getenv("CHECKOUT_RETRY_COUNT", "3"))
    CHECKOUT_RETRY_DELAY = int(os.getenv("CHECKOUT_RETRY_DELAY", "5"))
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = LOG_DIR / os.getenv("LOG_FILE", "tokoberkah.log")
    
    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-this-in-production")
    
    # Pagination
    ITEMS_PER_PAGE = 20
    
    # Timeout
    REQUEST_TIMEOUT = 30
    CHECKOUT_TIMEOUT = 120
    
class DevelopmentConfig(Config):
    """Development Configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production Configuration"""
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    """Testing Configuration"""
    DEBUG = True
    TESTING = True
    DATABASE_URL = "sqlite:///test.db"

# Get config based on environment
env = os.getenv("FLASK_ENV", "development")
if env == "production":
    config = ProductionConfig()
elif env == "testing":
    config = TestingConfig()
else:
    config = DevelopmentConfig()
