from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from uuid import UUID

app = FastAPI()

class NotesModel(BaseModel):
    id: UUID
    title: str = Field(title="The title of the item", min_length=1, max_length=100)
    body: str | None = Field(title="The description of the item", max_length=1000)
    
    
# health check route
@app.get("/health", status_code=200)
async def health_check():
    return {"status": "ok"}

# /notes route
@app.get("/notes", status_code=200, response_model=NotesModel)
async def add_notes():
    return 

@app.post("/notes", status_code=201, response_model=NotesModel)
async def get_notes(notes: NotesModel):
    if notes.title is None:
        raise HTTPException(status_code=400, detail="Invalid request. Empty title field.")
    return {"item": notes}