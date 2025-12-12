from fastapi import FastAPI

app = FastAPI(
    title="Face Skin Analysis API",
    version="0.1.0",
)

app.include_router(analyze.router)