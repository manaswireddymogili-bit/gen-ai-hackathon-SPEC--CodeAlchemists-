from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# 👉 Import AI functions
from ai_engine.script_ai import (
    generate_script,
    generate_characters,
    generate_scenes,
    generate_shots,
    generate_budget,
    generate_timeline
)

# 👉 Create FastAPI app
app = FastAPI()

# 👉 Enable CORS (Frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 👉 Request model
class IdeaRequest(BaseModel):
    idea: str

# 👉 Root route
@app.get("/")
def home():
    return {"message": "Scriptoria Backend Running Successfully 🚀"}

# 🎬 Script Generator
@app.post("/generate-script")
def script(data: IdeaRequest):
    return {"result": generate_script(data.idea)}

# 👥 Character Generator
@app.post("/generate-characters")
def characters(data: IdeaRequest):
    return {"result": generate_characters(data.idea)}

# 🎭 Scene Generator
@app.post("/generate-scenes")
def scenes(data: IdeaRequest):
    return {"result": generate_scenes(data.idea)}

# 🎥 Shot List Generator
@app.post("/generate-shots")
def shots(data: IdeaRequest):
    return {"result": generate_shots(data.idea)}

# 💰 Budget Generator
@app.post("/generate-budget")
def budget(data: IdeaRequest):
    return {"result": generate_budget(data.idea)}

# 🗓 Timeline Generator
@app.post("/generate-timeline")
def timeline(data: IdeaRequest):
    return {"result": generate_timeline(data.idea)}

