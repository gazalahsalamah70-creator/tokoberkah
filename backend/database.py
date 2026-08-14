"""Database Configuration & Models"""

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, Float, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from backend.config import config

engine = create_engine(config.DATABASE_URL, echo=config.API_DEBUG)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    """User Model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(String, unique=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    accounts = relationship("ShopeeAccount", back_populates="user", cascade="all, delete-orphan")
    items = relationship("CheckoutItem", back_populates="user", cascade="all, delete-orphan")
    schedules = relationship("CheckoutSchedule", back_populates="user", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="user", cascade="all, delete-orphan")
    logs = relationship("Log", back_populates="user", cascade="all, delete-orphan")

class ShopeeAccount(Base):
    """Shopee Account Model"""
    __tablename__ = "shopee_accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    account_name = Column(String, index=True)
    username = Column(String)
    email = Column(String)
    phone = Column(String)
    session_token = Column(Text)
    cookies = Column(Text)
    is_verified = Column(Boolean, default=False)
    last_login = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="accounts")

class CheckoutItem(Base):
    """Item untuk Auto Checkout"""
    __tablename__ = "checkout_items"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    shop_id = Column(String, index=True)
    product_id = Column(String, index=True)
    product_name = Column(String)
    item_id = Column(String)  # Variant ID
    variant_name = Column(String)
    quantity = Column(Integer, default=1)
    price = Column(Float)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="items")

class CheckoutSchedule(Base):
    """Jadwal Auto Checkout"""
    __tablename__ = "checkout_schedules"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    schedule_name = Column(String)
    scheduled_time = Column(DateTime, index=True)
    is_active = Column(Boolean, default=True)
    is_executed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    executed_at = Column(DateTime)
    
    user = relationship("User", back_populates="schedules")

class Order(Base):
    """Riwayat Order"""
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    order_id = Column(String, unique=True, index=True)
    shop_id = Column(String)
    product_ids = Column(Text)  # JSON array
    total_price = Column(Float)
    status = Column(String)  # pending, completed, cancelled
    payment_method = Column(String)
    voucher_applied = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="orders")

class Log(Base):
    """Activity Log"""
    __tablename__ = "logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    action = Column(String)  # login, checkout, error, etc
    details = Column(Text)
    status = Column(String)  # success, failed, pending
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    
    user = relationship("User", back_populates="logs")

def init_db():
    """Initialize database"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database initialized successfully!")

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
