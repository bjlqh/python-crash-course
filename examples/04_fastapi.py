"""
FastAPI 示例 - 简单的 REST API
运行: uvicorn examples.04_fastapi:app --reload

访问:
- http://localhost:8000/ - 根路径
- http://localhost:8000/items/1 - 获取 item
- http://localhost:8000/docs - 自动生成的 API 文档
"""
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="Python 速通 API", version="1.0.0")


# 数据模型
class Item(BaseModel):
    id: int
    name: str
    price: float
    description: Optional[str] = None


class User(BaseModel):
    name: str
    age: int
    email: Optional[str] = None


# 模拟数据库
items_db = [
    {"id": 1, "name": "iPhone", "price": 999.0, "description": "智能手机"},
    {"id": 2, "name": "MacBook", "price": 1999.0, "description": "笔记本电脑"},
]


# ========== 路由 ==========

@app.get("/")
def read_root():
    """根路径 - 返回欢迎信息"""
    return {"message": "Hello, Python Crash Course!"}


@app.get("/items", response_model=List[Item])
def list_items():
    """获取所有 items"""
    return items_db


@app.get("/items/{item_id}")
def get_item(item_id: int):
    """根据 ID 获取 item"""
    for item in items_db:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}


@app.post("/items")
def create_item(item: Item):
    """创建新 item"""
    items_db.append(item.dict())
    return {"message": "Item created", "item": item}


@app.post("/users")
def create_user(user: User):
    """创建用户"""
    return {
        "message": f"User {user.name} created",
        "user": user.dict()
    }


@app.get("/search")
def search_items(q: Optional[str] = None, min_price: float = 0):
    """搜索 items
    
    参数:
    - q: 关键词
    - min_price: 最低价格
    """
    results = items_db
    if q:
        results = [i for i in results if q.lower() in i["name"].lower()]
    results = [i for i in results if i["price"] >= min_price]
    return {"query": q, "min_price": min_price, "results": results}
