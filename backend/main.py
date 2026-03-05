from fastapi import FastAPI, File, UploadFile
import os
import aiofiles 
import uvicorn
from pathlib import Path
import time
from fastapi.concurrency import run_in_threadpool
from PIL import Image


UPLOAD_DIR = "static/uploads"
THUMB_DIR = "static/thumbs"
for d in [UPLOAD_DIR, THUMB_DIR]:
    if not os.path.exists(d):
        os.makedirs(d)
    
app = FastAPI()

def make_thumbnail(source_path, thumb_path):
    with Image.open(source_path) as img:
        img.thumbnail((250, 250))
        img.save(thumb_path)
        
        

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    first_name = str(int(time.time()))
    last_name = os.path.splitext(file.filename)[1]
    full_name = first_name + '.' + last_name
    
    
    file_path = os.path.join(UPLOAD_DIR,full_name )
    thumb_path = os.path.join(THUMB_DIR, full_name)
        

        
    async with aiofiles.open(file_path, "wb") as out_file:
        
        while content := await file.read(1024*1024):
            await out_file.write(content)
            
    await run_in_threadpool(make_thumbnail, file_path, thumb_path)
    
    
    
    return {
        "message": "Upload complete", 
        "filename": full_name,
        "thumbnail": f"/static/thumbs/{full_name}"
    }
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1",port=8000,reload=True)