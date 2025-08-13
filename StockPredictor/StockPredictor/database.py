import os
import sqlalchemy as sa
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import bcrypt

# Database setup
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///stock_app.db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to user's stock watchlist
    watchlist = relationship("UserStock", back_populates="user")

class UserStock(Base):
    __tablename__ = "user_stocks"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    symbol = Column(String, nullable=False)
    target_price = Column(Float, nullable=True)
    current_price = Column(Float, nullable=True)
    target_reached = Column(Boolean, default=False)
    added_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="watchlist")

# Database functions
def create_tables():
    """Create database tables"""
    Base.metadata.create_all(bind=engine)

def get_db_session():
    """Get database session"""
    return SessionLocal()

def hash_password(password: str) -> str:
    """Hash password using bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    """Verify password against hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

def create_user(db, username: str, email: str, password: str):
    """Create new user"""
    hashed_password = hash_password(password)
    user = User(username=username, email=email, hashed_password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db, username: str, password: str):
    """Authenticate user"""
    user = db.query(User).filter(User.username == username).first()
    if user and verify_password(password, user.hashed_password):
        return user
    return None

def add_stock_to_watchlist(db, user_id: int, symbol: str, target_price: float | None = None):
    """Add stock to user's watchlist"""
    # Check if stock already exists for user
    existing = db.query(UserStock).filter(
        UserStock.user_id == user_id, 
        UserStock.symbol == symbol
    ).first()
    
    if existing:
        return None  # Stock already in watchlist
    
    user_stock = UserStock(
        user_id=user_id, 
        symbol=symbol.upper(), 
        target_price=target_price
    )
    db.add(user_stock)
    db.commit()
    db.refresh(user_stock)
    return user_stock

def update_stock_price(db, user_id: int, symbol: str, current_price: float):
    """Update current price and check if target is reached"""
    try:
        user_stock = db.query(UserStock).filter(
            UserStock.user_id == user_id,
            UserStock.symbol == symbol
        ).first()
        
        if user_stock:
            # Convert numpy float to Python float
            user_stock.current_price = float(current_price)
            
            # Check if target price is reached
            if (user_stock.target_price and 
                float(current_price) >= user_stock.target_price and 
                not user_stock.target_reached):
                user_stock.target_reached = True
            
            db.commit()
            return user_stock
    except Exception as e:
        db.rollback()
        print(f"Error updating stock price: {e}")
    return None

def get_user_watchlist(db, user_id: int):
    """Get user's stock watchlist"""
    return db.query(UserStock).filter(UserStock.user_id == user_id).all()

def remove_stock_from_watchlist(db, user_id: int, symbol: str):
    """Remove stock from user's watchlist"""
    user_stock = db.query(UserStock).filter(
        UserStock.user_id == user_id,
        UserStock.symbol == symbol
    ).first()
    
    if user_stock:
        db.delete(user_stock)
        db.commit()
        return True
    return False

# Initialize database
if __name__ == "__main__":
    create_tables()