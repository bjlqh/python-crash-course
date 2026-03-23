"""
Python 文件操作示例
运行: python examples/03_file_io.py
"""
import json
from pathlib import Path


# ========== 使用 pathlib (推荐) ==========
print("=" * 50)
print("文件操作 - pathlib")
print("=" * 50)

# 创建目录
data_dir = Path("temp_data")
data_dir.mkdir(exist_ok=True)

# 写入文件
file_path = data_dir / "example.txt"
file_path.write_text("Hello, Python!\n第二行", encoding="utf-8")
print(f"写入: {file_path}")

# 读取文件
content = file_path.read_text(encoding="utf-8")
print(f"读取内容:\n{content}")


# ========== JSON 操作 ==========
print("\n" + "=" * 50)
print("JSON 操作")
print("=" * 50)

data = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "Java", "AI"],
    "address": {
        "city": "Beijing",
        "zip": "100000"
    }
}

# 写入 JSON
json_path = data_dir / "data.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"JSON 写入: {json_path}")

# 读取 JSON
with open(json_path, "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(f"JSON 读取: {loaded}")

# JSON 字符串
json_str = json.dumps(data, ensure_ascii=False, indent=2)
print(f"JSON 字符串:\n{json_str}")


# ========== CSV 操作 ==========
print("\n" + "=" * 50)
print("CSV 操作")
print("=" * 50)

import csv

csv_path = data_dir / "users.csv"

# 写入 CSV
users = [
    ["name", "age", "city"],
    ["Alice", 25, "Beijing"],
    ["Bob", 30, "Shanghai"],
    ["Carol", 28, "Shenzhen"],
]

with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(users)
print(f"CSV 写入: {csv_path}")

# 读取 CSV
print("CSV 内容:")
with open(csv_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"  {row}")


# ========== 清理 ==========
print("\n" + "=" * 50)
print("清理临时文件")
print("=" * 50)

import shutil
shutil.rmtree(data_dir)
print(f"删除目录: {data_dir}")

print("\n完成!")
