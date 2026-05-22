from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Controllers.authenticationController import router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "name":"vishalini",
        "roll":4516
    }

@app.get("/welcome")
def welcome():
    return "VISHALINI WELCOMES U 💗"