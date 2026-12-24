from fastapi import FastAPI
from pydantic import BaseModel, Field, model_validator
from typing import ClassVar
from itertools import count

app = FastAPI()


class NotesBase(BaseModel):
    title: str = Field(title="The title of the item", min_length=1, max_length=100)
    body: str | None = Field(title="The description of the item", default=None, max_length=1000)
    
        
class Notes(NotesBase):
    _counter: ClassVar[count] = count(1)
    id: int = Field(default=0, )

    @model_validator(mode="after")
    def assign_id(self):
        if self.id == 0:
            self.id = next(self._counter)
        return self


notesList: list[Notes] = []


# health check route
@app.get("/health", status_code=200)
async def health_check():
    return {"status": "ok"}


# /notes route
@app.get("/notes", status_code=200, response_model=list[Notes])
async def get_notes():
    return notesList


@app.post("/notes", status_code=201, response_model=Notes)
async def add_notes(notes: NotesBase):
    note = Notes(**notes.model_dump())
    notesList.append(note)
    return note