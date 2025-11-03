import webbrowser
from fastapi import FastAPI
import uvicorn
from starlette.middleware.cors import CORSMiddleware

from modelTTS import TextToSpeechController
from router import userController, AuthenAndAuthoController
from router.StudentRouter import StudentDashboardController

app = FastAPI(
    title="User API",
    description="Demo FastAPI với Swagger",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(userController.router)
app.include_router(AuthenAndAuthoController.router)
app.include_router(StudentDashboardController.router)
app.include_router(TextToSpeechController.router)
@app.get("/")
def ping():
    return {"message": "hello world"}
# Tự mở swagger khi server start (chỉ mở 1 lần)
@app.on_event("startup")
async def startup_event():
    import threading, time
    def open_browser():
        time.sleep(1)  # chờ server chạy lên
        webbrowser.open("http://127.0.0.1:8000/docs")
    threading.Thread(target=open_browser).start()

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)