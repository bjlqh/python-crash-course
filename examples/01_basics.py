"""
Python 基础语法示例
运行: python examples/01_basics.py
"""

# ========== 1. 变量与数据类型 ==========
print("=" * 50)
print("1. 变量与数据类型")
print("=" * 50)

# 数字
age = 25
price = 19.99
is_valid = True

# 字符串
name = "Alice"
message = f"Hello, {name}! You are {age} years old."
print(message)

# List (类似 Java ArrayList)
numbers = [1, 2, 3, 4, 5]
numbers.append(6)
print(f"List: {numbers}")
print(f"第一个: {numbers[0]}, 最后一个: {numbers[-1]}")
print(f"切片 [1:4]: {numbers[1:4]}")

# Dictionary (类似 Java HashMap)
user = {
    "name": "Bob",
    "age": 30,
    "city": "Beijing"
}
user["email"] = "bob@example.com"
print(f"Dict: {user}")

# 列表推导式
squares = [x**2 for x in range(10)]
print(f"Squares: {squares}")

evens = [x for x in range(10) if x % 2 == 0]
print(f"Evens: {evens}")


# ========== 2. 控制流 ==========
print("\n" + "=" * 50)
print("2. 控制流")
print("=" * 50)

score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
print(f"Score: {score}, Grade: {grade}")

# 三元表达式
status = "及格" if score >= 60 else "不及格"
print(f"Status: {status}")

# for 循环
print("For loop:")
for i in range(5):
    print(f"  {i}", end="")
print()

# while 循环
print("While loop:")
count = 0
while count < 3:
    print(f"  {count}", end="")
    count += 1
print()


# ========== 3. 函数 ==========
print("\n" + "=" * 50)
print("3. 函数")
print("=" * 50)

def greet(name, greeting="Hello"):
    """打招呼函数"""
    return f"{greeting}, {name}!"

print(greet("Alice"))
print(greet("Bob", "Hi"))

# Lambda
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# 高阶函数
nums = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, nums))
print(f"Doubled: {doubled}")


# ========== 4. 异常处理 ==========
print("\n" + "=" * 50)
print("4. 异常处理")
print("=" * 50)

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"捕获错误: {e}")
finally:
    print("清理工作")


print("\n" + "=" * 50)
print("示例运行完成!")
print("=" * 50)
