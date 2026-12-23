from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def healthCheck():
    return {"message": "App is live and working correctly."}