# Python 速通课程 - Java 开发者版

> 有 Java 基础？2 小时上手 Python。

---

## 目录

1. [环境搭建](#1-环境搭建)
2. [基础语法对比](#2-基础语法对比-java-vs-python)
3. [数据类型](#3-数据类型)
4. [控制流](#4-控制流)
5. [函数](#5-函数)
6. [面向对象](#6-面向对象)
7. [文件操作](#7-文件操作)
8. [常用标准库](#8-常用标准库)
9. [实战练习](#9-实战练习)

---

## 1. 环境搭建

### 安装 Python
```bash
# macOS
brew install python

# Windows
# 官网下载: https://python.org

# 验证
python --version  # Python 3.12+
```

### 创建虚拟环境
```bash
# 创建
python -m venv venv

# 激活
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# 退出
deactivate
```

---

## 2. 基础语法对比 (Java vs Python)

| Java | Python |
|------|--------|
| 编译型 | 解释型 |
| 强类型 `String s = "hello"` | 动态类型 `s = "hello"` |
| 花括号 `{}` | 缩进 (4空格) |
| 分号 `;` | 不需要 |
| `public static void main` | 直接写代码 |

### Hello World

**Java:**
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello World");
    }
}
```

**Python:**
```python
print("Hello World")
```

---

## 3. 数据类型

### 基本类型

```python
# 数字
age = 25              # int
price = 19.99         # float
is_valid = True       # bool (首字母大写)

# 字符串
name = "Alice"
multiline = """
多行
字符串
"""

# 格式化 (f-string, 类似 Java 的 String.format)
message = f"Hello, {name}! You are {age} years old."
```

### 容器类型

```python
# List (类似 Java ArrayList)
numbers = [1, 2, 3, 4, 5]
numbers.append(6)           # 添加
numbers[0]                  # 访问: 1
numbers[-1]                 # 最后一个: 6
numbers[1:4]                # 切片: [2, 3, 4]

# Dictionary (类似 Java HashMap)
user = {
    "name": "Bob",
    "age": 30,
    "city": "Beijing"
}
user["email"] = "bob@example.com"  # 添加/修改
user.get("phone", "N/A")           # 安全获取

# Tuple (不可变列表)
point = (3, 4)

# Set (类似 Java HashSet)
unique_nums = {1, 2, 3, 3, 3}  # {1, 2, 3}
```

### 列表/字典推导式 (Python 特色)

```python
# 列表推导式
squares = [x**2 for x in range(10)]           # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# 字典推导式
square_dict = {x: x**2 for x in range(5)}     # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

---

## 4. 控制流

```python
# if-elif-else
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

# 三元表达式 (类似 Java ?:)
status = "及格" if score >= 60 else "不及格"

# for 循环
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for num in [1, 2, 3]:
    print(num)

# while 循环
count = 0
while count < 5:
    count += 1

# 遍历字典
for key, value in user.items():
    print(f"{key}: {value}")
```

---

## 5. 函数

```python
# 定义函数
def greet(name, greeting="Hello"):
    """函数的文档字符串 (docstring)"""
    return f"{greeting}, {name}!"

# 调用
greet("Alice")                    # Hello, Alice!
greet("Bob", "Hi")                # Hi, Bob!
greet(name="Carol")               # Hello, Carol!

# 可变参数 (*args 类似 Java 可变参数)
def sum_all(*numbers):
    return sum(numbers)

sum_all(1, 2, 3, 4)               # 10

# 关键字参数 (**kwargs 类似 Map)
def create_user(**kwargs):
    return kwargs

create_user(name="Alice", age=25)  # {'name': 'Alice', 'age': 25}

# Lambda (类似 Java 箭头函数)
square = lambda x: x ** 2
square(5)                         # 25

# 高阶函数
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))      # [2, 4, 6, 8, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers)) # [2, 4]
```

---

## 6. 面向对象

```python
class Person:
    # 类属性
    species = "Homo sapiens"
    
    # 构造方法 (类似 Java 构造函数)
    def __init__(self, name, age):
        self.name = name      # 实例属性
        self._age = age       # 约定: protected
        self.__secret = "xxx" # 名称修饰: private
    
    # 实例方法
    def introduce(self):
        return f"I'm {self.name}, {self._age} years old"
    
    # 类方法
    @classmethod
    def create_anonymous(cls):
        return cls("Anonymous", 0)
    
    # 静态方法
    @staticmethod
    def is_adult(age):
        return age >= 18
    
    # property (类似 Java getter/setter)
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

# 继承
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
    
    def introduce(self):  # 方法重写
        base = super().introduce()
        return f"{base}, ID: {self.student_id}"

# 使用
alice = Student("Alice", 20, "S001")
alice.introduce()
```

---

## 7. 文件操作

```python
# 读取文件 (推荐 with 语句，自动关闭)
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()           # 全部读取
    lines = f.readlines()        # 按行读取

# 写入文件
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("Hello\n")
    f.writelines(["Line 1\n", "Line 2\n"])

# 追加模式
with open("log.txt", "a") as f:
    f.write("New log entry\n")

# JSON 处理
import json

data = {"name": "Alice", "age": 25}
json_str = json.dumps(data, ensure_ascii=False, indent=2)

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

with open("data.json", "r") as f:
    loaded = json.load(f)
```

---

## 8. 常用标准库

```python
import os
import sys
import datetime
import random
import re
from pathlib import Path

# os - 操作系统接口
os.getcwd()           # 当前目录
os.listdir(".")       # 列出文件
os.path.exists("file.txt")
os.path.join("dir", "file.txt")

# pathlib - 更现代的路径操作 (推荐)
path = Path("/home/user/documents")
path.exists()
path.is_file()
path.read_text()
path.write_text("content")

# datetime - 日期时间
now = datetime.datetime.now()
today = datetime.date.today()
future = now + datetime.timedelta(days=7)

# random
random.random()       # 0-1 随机小数
random.randint(1, 10) # 1-10 随机整数
random.choice(["a", "b", "c"])

# re - 正则表达式
pattern = r"\d+"
re.findall(pattern, "Age: 25, Score: 90")  # ['25', '90']
re.match(r"Hello", "Hello World")

# 异常处理
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unknown error: {e}")
else:
    print("No error")
finally:
    print("Always execute")
```

---

## 9. 实战练习

### 练习 1: 数据处理器
```python
# 读取 CSV 文件，计算平均值，输出 JSON
import csv
import json

def process_data(input_file, output_file):
    scores = []
    with open(input_file, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            scores.append(int(row["score"]))
    
    result = {
        "count": len(scores),
        "average": sum(scores) / len(scores),
        "max": max(scores),
        "min": min(scores)
    }
    
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)
```

### 练习 2: 简单 Web API
```python
# 安装: pip install fastapi uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

# 运行: uvicorn main:app --reload
```

### 练习 3: 调用大模型 API
```python
import requests

def chat_with_ai(message):
    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": "Bearer YOUR_API_KEY"},
        json={
            "model": "gpt-3.5-turbo",
            "messages": [{"role": "user", "content": message}]
        }
    )
    return response.json()["choices"][0]["message"]["content"]
```

---

## 示例代码目录

| 文件 | 内容 |
|------|------|
| `examples/01_basics.py` | 基础语法：变量、控制流、函数 |
| `examples/02_oop.py` | 面向对象：类、继承、装饰器 |
| `examples/03_file_io.py` | 文件操作、JSON、CSV |
| `examples/04_fastapi.py` | Web API 开发 |
| `examples/05_java_to_python.py` | **Java 开发者必读**：思维转换 |
| `examples/06_utilities.py` | 实用工具代码片段 |
| `examples/07_ai_agent.py` | **AI Agent 开发入门** |

## 下一步

1. 完成上面的练习
2. 学 **异步编程** (`async/await`)
3. 学一个 Web 框架 (**FastAPI** 推荐)
4. 开始 **AI Agent** 开发

有问题随时问 👨‍🏫
