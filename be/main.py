from fastapi import FastAPI, UploadFile, File, Form
from storage import save_upload_file
from db import init_db,add_post,get_posts
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import shutil

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该限制为特定域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
app.mount("/thumbnails", StaticFiles(directory="thumbnails"), name="thumbnails")

@app.on_event("startup")
async def startup():
    await init_db()


@app.post("/api/post")
async def create_post(title: str = Form(...),
                      content: str = Form(...), 
                      file: UploadFile = File(...)
                      ):
    try:
        file_path, thumb_path = save_upload_file(file)
        await add_post(title, content, file_path, thumb_path)
        print(f"[Log] title: {title}, path: {file_path}")
        
        return {
            "status": "success",
            "message": "Post created successfully"
        }
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@app.get("/api/posts")
async def list_posts():
    try:
        posts = await get_posts()
        return posts
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})