from sqlalchemy import create_engine, Column, Integer, Float, Boolean, TIMESTAMP, text
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from urllib.parse import quote_plus

# MySQL Database Configuration - CHANGE THE PASSWORD!
MYSQL_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Advik@21",  # ⚠ CHANGE THIS in production (don’t hardcode!)
    "database": "fraud_detection_db",
    "port": 3306
}

# Encode password for DB URL
encoded_password = quote_plus(MYSQL_CONFIG['password'])

DB_URL = (
    f"mysql+pymysql://{MYSQL_CONFIG['user']}:{encoded_password}"
    f"@{MYSQL_CONFIG['host']}:{MYSQL_CONFIG['port']}/{MYSQL_CONFIG['database']}"
)

# Database setup
engine = create_engine(DB_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# ORM Model
class DBTransaction(Base):
    _tablename_ = "transactions"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    time_val = Column(Float)
    v1 = Column(Float); v2 = Column(Float); v3 = Column(Float); v4 = Column(Float)
    v5 = Column(Float); v6 = Column(Float); v7 = Column(Float); v8 = Column(Float)
    v9 = Column(Float); v10 = Column(Float); v11 = Column(Float); v12 = Column(Float)
    v13 = Column(Float); v14 = Column(Float); v15 = Column(Float); v16 = Column(Float)
    v17 = Column(Float); v18 = Column(Float); v19 = Column(Float); v20 = Column(Float)
    v21 = Column(Float); v22 = Column(Float); v23 = Column(Float); v24 = Column(Float)
    v25 = Column(Float); v26 = Column(Float); v27 = Column(Float); v28 = Column(Float)
    amount = Column(Float)
    prediction = Column(Boolean)
    probability = Column(Float)
    created_at = Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'))


# Create the table(s)
Base.metadata.create_all(bind=engine)


# Dependency for FastAPI
def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()