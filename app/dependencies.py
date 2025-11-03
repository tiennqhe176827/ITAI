from app.database import SessionLocal

# Hàm dependency tạo session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
