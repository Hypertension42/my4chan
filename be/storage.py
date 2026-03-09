import os
import shutil
from PIL import Image
from typing import Tuple

UPLOAD_DIR = "uploads"
THUMB_DIR = "thumbnails"

# 确保目录存在
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(THUMB_DIR, exist_ok=True)

def allowed_file(filename: str) -> bool:
    """检查文件扩展名是否被允许"""
    allowed_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp'}
    _, ext = os.path.splitext(filename.lower())
    return ext in allowed_extensions

def save_upload_file(file) -> Tuple[str, str]:
    """
    保存上传的文件并生成缩略图
    
    Args:
        file: 上传的文件对象
        
    Returns:
        tuple: (原图路径, 缩略图路径)
        
    Raises:
        ValueError: 当文件类型不被支持时
    """
    # 验证文件类型
    if not allowed_file(file.filename):
        raise ValueError(f"File type not allowed: {file.filename}")
    
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    thumb_path = os.path.join(THUMB_DIR, file.filename)
    
    # 确保文件名唯一，避免冲突
    counter = 1
    original_file_path = file_path
    original_thumb_path = thumb_path
    while os.path.exists(file_path) or os.path.exists(thumb_path):
        name, ext = os.path.splitext(original_file_path)
        thumb_name, thumb_ext = os.path.splitext(original_thumb_path)
        file_path = f"{name}_{counter}{ext}"
        thumb_path = f"{thumb_name}_{counter}{thumb_ext}"
        counter += 1
    
    # 保存原始文件
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # 生成缩略图
    try:
        img = Image.open(file_path)
        img.thumbnail((200, 200))
        img.save(thumb_path)
    except Exception as e:
        # 如果缩略图生成失败，删除已保存的原图
        os.remove(file_path)
        raise e
    
    return file_path, thumb_path