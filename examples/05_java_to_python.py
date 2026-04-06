"""
Python vs Java 思维转换 - 给 Java 开发者的特别提示
运行: python examples/05_java_to_python.py
"""

print("=" * 60)
print("Java 开发者转 Python - 关键思维转换")
print("=" * 60)

# ========== 1. 类型系统 ==========
print("\n【1. 类型系统】")
print("-" * 40)

# Java: String name = "Alice";
# Python: 不需要声明类型
name = "Alice"
age = 25
is_active = True

# Python 3.10+ 支持类型提示（可选，主要用于 IDE 和文档）
def greet(name: str, age: int) -> str:
    return f"Hello {name}, you are {age}"

print(f"类型提示函数: {greet('Bob', 30)}")
print("注意: Python 的类型提示是可选的，运行时不检查！")


# ========== 2. 真值判断 ==========
print("\n【2. 真值判断（比 Java 更宽松）】")
print("-" * 40)

# Java: if (str != null && !str.isEmpty())
# Python: 更简洁
empty_str = ""
null_str = None
zero = 0
empty_list = []

# 以下在 Python 中都视为 False
print(f"空字符串为假: {bool(empty_str)}")
print(f"None 为假: {bool(null_str)}")
print(f"0 为假: {bool(zero)}")
print(f"空列表为假: {bool(empty_list)}")

# 简洁的判空写法
user_input = ""
if not user_input:  # 相当于 Java 的 if (userInput == null || userInput.isEmpty())
    print("输入为空！")


# ========== 3. 字符串处理 ==========
print("\n【3. 字符串处理】")
print("-" * 40)

# Java: String.format("Hello %s", name)
# Python f-string 更简洁
name = "Alice"
age = 25
print(f"f-string: Hello {name}, age is {age}")

# 多行字符串（类似 Java 的文本块 """）
query = """
SELECT name, age
FROM users
WHERE age > 18
ORDER BY name
"""
print(f"多行字符串:\n{query}")


# ========== 4. 集合操作 ==========
print("\n【4. 集合操作（Python 更强大）】")
print("-" * 40)

# 列表推导式 - Python 特色，Java 没有直接等价物
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 过滤 + 转换 一行搞定
evens_squared = [x**2 for x in numbers if x % 2 == 0]
print(f"偶数平方: {evens_squared}")

# 等价的 Java Stream API:
# List<Integer> evensSquared = numbers.stream()
#     .filter(x -> x % 2 == 0)
#     .map(x -> x * x)
#     .collect(Collectors.toList());

# 字典推导式
dict_comp = {x: x**2 for x in range(5)}
print(f"字典推导式: {dict_comp}")


# ========== 5. 函数是一等公民 ==========
print("\n【5. 函数是一等公民】")
print("-" * 40)

# 函数可以赋值给变量
shout = str.upper
print(f"函数作为变量: {shout('hello')}")

# 函数可以作为参数
names = ["alice", "bob", "charlie"]
upper_names = list(map(str.upper, names))
print(f"map 应用: {upper_names}")

# 函数可以返回函数（闭包）
def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

triple = make_multiplier(3)
print(f"闭包 - 3倍: {triple(10)}")


# ========== 6. 上下文管理器（替代 try-finally） ==========
print("\n【6. 上下文管理器 - with 语句】")
print("-" * 40)

# Java:
# try (BufferedReader br = new BufferedReader(new FileReader("file.txt"))) {
#     String line;
#     while ((line = br.readLine()) != null) {
#         System.out.println(line);
#     }
# }

# Python: 更简洁，自动关闭
import tempfile
import os

# 创建临时文件演示
with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
    f.write("Line 1\nLine 2\nLine 3")
    temp_path = f.name

try:
    with open(temp_path, 'r') as f:
        content = f.read()
        print(f"文件内容:\n{content}")
finally:
    os.unlink(temp_path)  # 清理临时文件


# ========== 7. EAFP vs LBYL ==========
print("\n【7. EAFP vs LBYL 哲学】")
print("-" * 40)

data = {"name": "Alice", "age": 25}

# LBYL (Look Before You Leap) - Java 风格
if "email" in data:
    email = data["email"]
else:
    email = "unknown"
print(f"LBYL 结果: {email}")

# EAFP (Easier to Ask for Forgiveness than Permission) - Python 风格
try:
    email = data["email"]
except KeyError:
    email = "unknown"
print(f"EAFP 结果: {email}")

# 更 Pythonic 的写法
email = data.get("email", "unknown")
print(f"get() 方法: {email}")


# ========== 8. 解包操作 ==========
print("\n【8. 解包操作】")
print("-" * 40)

# 元组解包
point = (3, 4)
x, y = point
print(f"坐标: x={x}, y={y}")

# 列表解包
first, *middle, last = [1, 2, 3, 4, 5]
print(f"解包: first={first}, middle={middle}, last={last}")

# 字典解包
def print_user(name, age, city="Unknown"):
    print(f"User: {name}, {age}, {city}")

user_dict = {"name": "Bob", "age": 30, "city": "Beijing"}
print_user(**user_dict)  # 相当于 print_user(name="Bob", age=30, city="Beijing")


# ========== 9. 装饰器（类似 Java 注解） ==========
print("\n【9. 装饰器】")
print("-" * 40)

import functools
import time

def timing(func):
    """计算函数执行时间的装饰器"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} 耗时: {elapsed:.4f}秒")
        return result
    return wrapper

@timing
def slow_function():
    time.sleep(0.1)
    return "Done"

result = slow_function()
print(f"结果: {result}")


# ========== 10. 生成器（惰性求值） ==========
print("\n【10. 生成器 - 处理大数据】")
print("-" * 40)

# Java Stream 的惰性求值
# Python 生成器类似，但更轻量

def fibonacci(n):
    """生成前 n 个斐波那契数"""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# 生成器不会一次性创建所有数据，而是按需生成
print("斐波那契数列:")
for num in fibonacci(10):
    print(f"  {num}", end="")
print()

# 生成器表达式（类似列表推导式，但惰性）
sum_of_squares = sum(x**2 for x in range(1000000))  # 不会创建中间列表
print(f"大数平方和: {sum_of_squares}")


print("\n" + "=" * 60)
print("总结: Python 代码通常比 Java 更短，更灵活")
print("但 Java 的静态类型在大型项目中更有优势")
print("两者各有适用场景！")
print("=" * 60)
