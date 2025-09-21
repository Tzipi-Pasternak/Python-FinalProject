from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from api import endpoints

app = FastAPI()

app.mount("/graphs", StaticFiles(directory="generated_graphs"), name="graphs")

app.include_router(endpoints.router)
