from fastapi import FastAPI
import uvicorn

app = FastAPI()


# Yêu cầu 1: Endpoint Health check
@app.get("/health")
def health_check():
    return {"status": "ok"}


# Yêu cầu 2: Endpoint Chào mừng
@app.get("/")
def read_root():
    return {"message": "Xin chào! Hello FastAPI Level 0"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)