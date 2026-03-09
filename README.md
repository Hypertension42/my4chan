# 4chan Mini Clone

一个简单的论坛应用，模仿经典的 4chan 风格。

## 功能特性

- 发布带图片的帖子
- 自动生成图片缩略图
- 4chan 风格的用户界面
- 响应式布局

## 技术栈

- 后端：FastAPI
- 数据库：SQLite
- 前端：HTML/CSS/JavaScript
- 图像处理：Pillow

## 安装与运行

1. 克隆项目：
```bash
git clone <repository-url>
cd <project-directory>
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. 运行后端服务器：
```bash
cd be
uvicorn main:app --reload
```

4. 打开前端页面：
在浏览器中打开 `fe/index.html` 文件

## API 接口

- `POST /api/post` - 创建新帖子（包含标题、内容和图片）
- `GET /api/posts` - 获取所有帖子列表

## 项目结构

```
├── be/                 # 后端代码
│   ├── main.py         # FastAPI 应用主文件
│   ├── db.py           # 数据库操作
│   ├── storage.py      # 文件存储处理
│   ├── models.py       # 数据模型定义
│   └── uploads/        # 上传的原始图片
│   └── thumbnails/     # 生成的缩略图
├── fe/                 # 前端代码
│   └── index.html      # 主页面
├── requirements.txt    # 项目依赖
└── .gitignore          # Git 忽略规则
```

## 使用说明

1. 在前端页面填写标题和内容
2. 选择一张图片进行上传
3. 点击"发帖"按钮发布
4. 新发布的帖子会显示在页面下方