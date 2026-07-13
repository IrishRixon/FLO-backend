from app.api import routing
from fastapi import FastAPI

app = routing(FastAPI())

