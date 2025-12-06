from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.game_routes import router as chat_router 

app = FastAPI(title="Life Sim Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow your React app
    allow_credentials=True,
    allow_methods=["*"], # Allow POST, GET, OPTIONS, etc.
    allow_headers=["*"], # Allow all headers
)

app.include_router(chat_router)

@app.get("/")
def health_check():
    return {"status": "ok", "message": "Life Sim Engine is running"}
