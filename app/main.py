from fastapi import FastAPI
from api.v1.routes import router as api_router
from database import engine
from models.property import Base

# Tạo các bảng trong database (chạy 1 lần đầu)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Real Estate API")

# Gắn router
app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)  # Sửa từ "main:app" thành app