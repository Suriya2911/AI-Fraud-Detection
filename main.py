from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, Float, Boolean, TIMESTAMP, text
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError
from urllib.parse import quote_plus
from sqlalchemy.orm import Session

# MySQL Database Configuration - CHANGE THE PASSWORD!
MYSQL_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Advik@21",  # CHANGE THIS to your MySQL root password
    "database": "fraud_detection_db",
    "port": 3306
}

encoded_password =quote_plus(MYSQL_CONFIG['password'])

DB_URL = f"mysql+pymysql://{MYSQL_CONFIG['user']}:{encoded_password}@{MYSQL_CONFIG['host']}:{MYSQL_CONFIG['port']}/{MYSQL_CONFIG['database']}"

# Database setup
engine = create_engine(DB_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class DBTransaction(Base):
    __tablename__ = "transactions"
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

# Create the table
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic models
class Transaction(BaseModel):
    Time: float
    V1: float; V2: float; V3: float; V4: float; V5: float; V6: float; V7: float
    V8: float; V9: float; V10: float; V11: float; V12: float; V13: float; V14: float
    V15: float; V16: float; V17: float; V18: float; V19: float; V20: float; V21: float
    V22: float; V23: float; V24: float; V25: float; V26: float; V27: float; V28: float
    Amount: float

class PredictionRequest(BaseModel):
    transaction: Transaction
    prediction: int
    probability: float

# FastAPI App
app = FastAPI(title="AI Fraud Detection API", version="1.0")

@app.post("/predict")
async def predict(request: PredictionRequest, db: Session = Depends(get_db)):
    try:
        transaction = request.transaction
        prediction = request.prediction
        probability = request.probability

        # Save to MySQL database
        db_record = DBTransaction(
            time_val=transaction.Time,
            v1=transaction.V1, v2=transaction.V2, v3=transaction.V3, v4=transaction.V4,
            v5=transaction.V5, v6=transaction.V6, v7=transaction.V7, v8=transaction.V8,
            v9=transaction.V9, v10=transaction.V10, v11=transaction.V11, v12=transaction.V12,
            v13=transaction.V13, v14=transaction.V14, v15=transaction.V15, v16=transaction.V16,
            v17=transaction.V17, v18=transaction.V18, v19=transaction.V19, v20=transaction.V20,
            v21=transaction.V21, v22=transaction.V22, v23=transaction.V23, v24=transaction.V24,
            v25=transaction.V25, v26=transaction.V26, v27=transaction.V27, v28=transaction.V28,
            amount=transaction.Amount,
            prediction=bool(prediction),
            probability=probability
        )

        db.add(db_record)
        db.commit()
        db.refresh(db_record)

        return {
            "status": "success",
            "database_id": db_record.id,
            "message": "Transaction saved to MySQL database successfully!"
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/")
def home():
    return {"message": "AI Powered Fraud Detection API", "status": "active"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "MySQL"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "MySQL"}

@app.get("/transactions")
def get_transactions(db: Session = Depends(get_db)):
    try:
        transactions = db.query(DBTransaction).all()
        return {
            "status": "success",
            "count": len(transactions),
            "data": [
                {
                    "id": t.id,
                    "time_val": t.time_val,
                    "amount": t.amount,
                    "prediction": t.prediction,
                    "probability": t.probability,
                    "created_at": t.created_at
                }
                for t in transactions
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching transactions: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)