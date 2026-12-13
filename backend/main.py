from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import setting

from routers import story, job
from db.database import create_tables

create_tables()




app = FastAPI(
    title="Choose Your Own Adventure Game API",
    description="api to generate cool stories",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# allows us to communicate with different origins/ports
app.add_middleware(
    CORSMiddleware,
    allow_origins=setting.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(story.router)
app.include_router(job.router)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app="main:app", host="127.0.0.1", port=8000, reload=True)