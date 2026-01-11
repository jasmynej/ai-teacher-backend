from fastapi import FastAPI
app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Content API AI Teacher Assistant"}