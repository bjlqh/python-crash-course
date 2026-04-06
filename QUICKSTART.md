# 快速开始

## 1. 环境准备

```bash
# 创建虚拟环境
python -m venv venv

# 激活 (macOS/Linux)
source venv/bin/activate

# 激活 (Windows)
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

## 2. 运行示例

```bash
# 基础语法示例
python examples/01_basics.py

# 面向对象示例
python examples/02_oop.py

# 文件操作示例
python examples/03_file_io.py

# FastAPI 示例
cd examples
uvicorn 04_fastapi:app --reload

# Java 开发者思维转换（推荐！）
python examples/05_java_to_python.py

# 实用工具代码
python examples/06_utilities.py

# AI Agent 入门
python examples/07_ai_agent.py
```

## 3. 练习

完成 `exercises/` 目录下的练习，然后运行测试：

```bash
python -m pytest exercises/test_exercises.py -v
```
