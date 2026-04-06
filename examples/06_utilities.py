"""
实用工具示例 - 日常开发常用代码片段
运行: python examples/06_utilities.py
"""

import json
import csv
import os
from datetime import datetime, timedelta
from pathlib import Path
import re
from collections import defaultdict, Counter

print("=" * 60)
print("实用工具代码示例")
print("=" * 60)


# ========== 1. 数据处理 ==========
print("\n【1. JSON 数据处理】")
print("-" * 40)

# 读取 JSON
sample_data = {
    "users": [
        {"name": "Alice", "age": 25, "city": "Beijing"},
        {"name": "Bob", "age": 30, "city": "Shanghai"},
        {"name": "Carol", "age": 28, "city": "Beijing"},
    ]
}

# 美化输出 JSON
json_str = json.dumps(sample_data, ensure_ascii=False, indent=2)
print(json_str)

# 按条件过滤
beijing_users = [u for u in sample_data["users"] if u["city"] == "Beijing"]
print(f"\n北京用户: {beijing_users}")

# 数据转换
user_names = [u["name"] for u in sample_data["users"]]
print(f"用户名列表: {user_names}")


# ========== 2. 文件操作 ==========
print("\n【2. 文件批量处理】")
print("-" * 40)

# 使用 pathlib（比 os.path 更现代）
base_path = Path("/tmp/demo_files")
base_path.mkdir(exist_ok=True)

# 批量创建文件
for i in range(3):
    file_path = base_path / f"file_{i}.txt"
    file_path.write_text(f"Content of file {i}")

# 批量读取
text_files = list(base_path.glob("*.txt"))
print(f"找到 {len(text_files)} 个文本文件:")
for f in text_files:
    print(f"  {f.name}: {f.read_text()}")

# 清理
import shutil
shutil.rmtree(base_path)
print("已清理临时文件")


# ========== 3. 日期时间处理 ==========
print("\n【3. 日期时间处理】")
print("-" * 40)

now = datetime.now()
print(f"当前时间: {now}")
print(f"格式化: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# 时间计算
future = now + timedelta(days=7)
print(f"一周后: {future.strftime('%Y-%m-%d')}")

# 解析字符串
date_str = "2024-03-15"
parsed = datetime.strptime(date_str, "%Y-%m-%d")
print(f"解析日期: {parsed}")


# ========== 4. 正则表达式 ==========
print("\n【4. 正则表达式】")
print("-" * 40)

text = """
联系方式:
邮箱: alice@example.com, bob@test.org
电话: 138-1234-5678, 13987654321
网址: https://example.com, http://test.site
"""

# 提取邮箱
emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
print(f"邮箱: {emails}")

# 提取电话
phones = re.findall(r'1[3-9]\d[-]?\d{4}[-]?\d{4}', text)
print(f"电话: {phones}")

# 提取网址
urls = re.findall(r'https?://[^\s]+', text)
print(f"网址: {urls}")


# ========== 5. 数据分组统计 ==========
print("\n【5. 数据分组统计】")
print("-" * 40)

orders = [
    {"category": "电子产品", "amount": 1000},
    {"category": "食品", "amount": 50},
    {"category": "电子产品", "amount": 2000},
    {"category": "服装", "amount": 300},
    {"category": "食品", "amount": 80},
]

# 按类别分组
by_category = defaultdict(list)
for order in orders:
    by_category[order["category"]].append(order["amount"])

print("按类别分组:")
for cat, amounts in by_category.items():
    print(f"  {cat}: {amounts}, 总计: {sum(amounts)}")

# 使用 Counter 统计
categories = [o["category"] for o in orders]
category_count = Counter(categories)
print(f"\n类别统计: {dict(category_count)}")


# ========== 6. 配置管理 ==========
print("\n【6. 配置管理】")
print("-" * 40)

# 环境变量读取（带默认值）
def get_config():
    return {
        "debug": os.getenv("DEBUG", "false").lower() == "true",
        "port": int(os.getenv("PORT", "8080")),
        "db_url": os.getenv("DATABASE_URL", "sqlite:///default.db"),
    }

config = get_config()
print(f"配置: {config}")


# ========== 7. 缓存装饰器 ==========
print("\n【7. 简单缓存实现】")
print("-" * 40)

def simple_cache(func):
    """简单的函数结果缓存"""
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
            print(f"  [计算] {func.__name__}{args}")
        else:
            print(f"  [缓存] {func.__name__}{args}")
        return cache[args]
    return wrapper

@simple_cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("计算斐波那契数列:")
print(f"  fib(5) = {fibonacci(5)}")
print(f"  fib(5) = {fibonacci(5)}")  # 这次走缓存
print(f"  fib(10) = {fibonacci(10)}")


# ========== 8. 日志记录 ==========
print("\n【8. 日志记录】")
print("-" * 40)

import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

logger.info("这是一条信息日志")
logger.warning("这是一条警告日志")


# ========== 9. 命令行参数处理 ==========
print("\n【9. 命令行参数处理】")
print("-" * 40)

import argparse

# 示例（不会真正解析，只是展示）
parser = argparse.ArgumentParser(description='示例程序')
parser.add_argument('--input', '-i', required=True, help='输入文件')
parser.add_argument('--output', '-o', default='output.txt', help='输出文件')
parser.add_argument('--verbose', '-v', action='store_true', help='详细输出')

print("命令行参数定义示例:")
print(parser.format_help())


# ========== 10. 性能计时 ==========
print("\n【10. 性能计时】")
print("-" * 40)

import time
from contextlib import contextmanager

@contextmanager
def timer(name):
    """上下文管理器 - 计时"""
    start = time.time()
    yield
    elapsed = time.time() - start
    print(f"{name} 耗时: {elapsed:.4f}秒")

with timer("列表操作"):
    # 模拟一些操作
    big_list = list(range(100000))
    _ = [x * 2 for x in big_list]


print("\n" + "=" * 60)
print("这些代码片段可以直接复制使用")
print("=" * 60)
