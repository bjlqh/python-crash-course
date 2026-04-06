"""
AI Agent 开发入门 - 使用大模型 API
运行: python examples/07_ai_agent.py

需要设置环境变量: OPENAI_API_KEY 或 DEEPSEEK_API_KEY
"""

import os
import json
import requests
from typing import List, Dict, Any

print("=" * 60)
print("AI Agent 开发入门")
print("=" * 60)


# ========== 1. 基础 API 调用 ==========
print("\n【1. 基础 API 调用】")
print("-" * 40)

def chat_with_openai(message: str, api_key: str = None) -> str:
    """调用 OpenAI API"""
    api_key = api_key or os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "错误: 请设置 OPENAI_API_KEY 环境变量"
    
    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-3.5-turbo",
                "messages": [{"role": "user", "content": message}]
            },
            timeout=30
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"API 调用失败: {e}"


# 模拟调用（没有 API key 时显示示例）
print("示例: 调用大模型 API")
print("代码已准备好，设置 OPENAI_API_KEY 后即可运行")


# ========== 2. 简单的 Agent 类 ==========
print("\n【2. 简单的 Agent 类】")
print("-" * 40)

class SimpleAgent:
    """简单的 AI Agent 实现"""
    
    def __init__(self, name: str = "Assistant"):
        self.name = name
        self.memory: List[Dict[str, str]] = []  # 对话历史
        self.tools: Dict[str, callable] = {}
    
    def register_tool(self, name: str, func: callable):
        """注册工具函数"""
        self.tools[name] = func
        print(f"  注册工具: {name}")
    
    def use_tool(self, name: str, *args, **kwargs):
        """使用工具"""
        if name not in self.tools:
            return f"工具 '{name}' 不存在"
        return self.tools[name](*args, **kwargs)
    
    def chat(self, message: str) -> str:
        """模拟对话（实际应调用 API）"""
        self.memory.append({"role": "user", "content": message})
        
        # 简单的关键词响应（实际应调用大模型）
        responses = {
            "hello": f"你好！我是 {self.name}。",
            "time": f"当前时间功能需要接入工具。",
            "weather": f"天气查询功能需要接入工具。",
        }
        
        for key, resp in responses.items():
            if key in message.lower():
                response = resp
                break
        else:
            response = f"我收到了: '{message}'。这是一个模拟响应。"
        
        self.memory.append({"role": "assistant", "content": response})
        return response
    
    def get_history(self) -> List[Dict[str, str]]:
        """获取对话历史"""
        return self.memory.copy()


# 创建 Agent 实例
agent = SimpleAgent("Python 助手")

# 注册一些工具
def get_current_time():
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def calculate(expression: str):
    """安全计算表达式"""
    try:
        # 只允许数字和基本运算符
        allowed = set("0123456789+-*/.() ")
        if not all(c in allowed for c in expression):
            return "非法表达式"
        return eval(expression)
    except Exception as e:
        return f"计算错误: {e}"

agent.register_tool("get_time", get_current_time)
agent.register_tool("calculate", calculate)

# 测试对话
print("\n对话测试:")
print(f"用户: Hello")
print(f"Agent: {agent.chat('Hello')}")

print(f"\n用户: 1+2+3 等于多少？")
print(f"Agent: 让我计算一下...")
result = agent.use_tool("calculate", "1+2+3")
print(f"计算结果: {result}")

print(f"\n用户: 现在几点？")
print(f"Agent: 当前时间是 {agent.use_tool('get_time')}")


# ========== 3. 工具调用模式 (Function Calling) ==========
print("\n【3. 工具调用模式】")
print("-" * 40)

# 定义工具 schema（OpenAI 格式）
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "获取指定城市的天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "发送邮件",
            "parameters": {
                "type": "object",
                "properties": {
                    "to": {"type": "string", "description": "收件人"},
                    "subject": {"type": "string", "description": "主题"},
                    "body": {"type": "string", "description": "正文"}
                },
                "required": ["to", "subject", "body"]
            }
        }
    }
]

print("工具定义 Schema:")
print(json.dumps(tools_schema, indent=2, ensure_ascii=False))


# ========== 4. 模拟 Function Calling 流程 ==========
print("\n【4. 模拟 Function Calling 流程】")
print("-" * 40)

class FunctionCallingAgent:
    """支持工具调用的 Agent"""
    
    def __init__(self):
        self.tools = {}
        self.tool_schemas = []
    
    def register_tool(self, name: str, description: str, func: callable, parameters: dict):
        self.tools[name] = func
        self.tool_schemas.append({
            "type": "function",
            "function": {
                "name": name,
                "description": description,
                "parameters": parameters
            }
        })
    
    def process_message(self, message: str) -> str:
        """处理用户消息（模拟）"""
        # 实际流程:
        # 1. 发送消息 + tools 给大模型
        # 2. 大模型决定是否需要调用工具
        # 3. 如果需要，执行工具并返回结果
        # 4. 大模型生成最终回复
        
        # 这里模拟大模型识别到需要调用工具
        if "天气" in message:
            return self._simulate_tool_call("get_weather", {"city": "北京"})
        elif "邮件" in message:
            return self._simulate_tool_call("send_email", {
                "to": "user@example.com",
                "subject": "测试邮件",
                "body": "这是测试内容"
            })
        else:
            return "直接回复: " + message
    
    def _simulate_tool_call(self, tool_name: str, params: dict) -> str:
        print(f"  [大模型决定调用工具] {tool_name}")
        print(f"  [参数] {params}")
        
        if tool_name in self.tools:
            result = self.tools[tool_name](**params)
            return f"工具执行结果: {result}"
        return f"工具 {tool_name} 未找到"


# 创建带工具调用的 Agent
fc_agent = FunctionCallingAgent()

# 注册工具实现
def mock_get_weather(city: str):
    return f"{city}今天晴天，25°C"

def mock_send_email(to: str, subject: str, body: str):
    return f"邮件已发送至 {to}"

fc_agent.register_tool(
    "get_weather",
    "获取指定城市的天气",
    mock_get_weather,
    {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}
)

fc_agent.register_tool(
    "send_email",
    "发送邮件",
    mock_send_email,
    {"type": "object", "properties": {
        "to": {"type": "string"},
        "subject": {"type": "string"},
        "body": {"type": "string"}
    }, "required": ["to", "subject", "body"]}
)

# 测试
print("\n用户: 北京天气怎么样？")
print(f"Agent: {fc_agent.process_message('北京天气怎么样？')}")

print("\n用户: 帮我发封邮件")
print(f"Agent: {fc_agent.process_message('帮我发封邮件')}")


# ========== 5. RAG 简单实现思路 ==========
print("\n【5. RAG (检索增强生成) 思路】")
print("-" * 40)

print("""
RAG 流程:
1. 文档切分 → 将长文档切成小块
2. 向量化 → 使用 embedding 模型转为向量
3. 存储 → 存入向量数据库 (如 Chroma, FAISS)
4. 检索 → 用户查询时，检索相关文档片段
5. 生成 → 将检索结果作为上下文，让大模型生成回答

伪代码示例:
```python
# 1. 加载文档
documents = load_documents("docs/")

# 2. 切分
chunks = split_text(documents, chunk_size=500)

# 3. 向量化并存储
embeddings = embedding_model.encode(chunks)
vector_store.add(chunks, embeddings)

# 4. 检索
query_embedding = embedding_model.encode(user_query)
relevant_chunks = vector_store.similarity_search(query_embedding, k=3)

# 5. 生成
context = "\n".join(relevant_chunks)
prompt = f"基于以下上下文回答问题:\n{context}\n\n问题: {user_query}"
response = llm.chat(prompt)
```
""")


print("\n" + "=" * 60)
print("AI Agent 开发要点:")
print("1. 学会调用大模型 API")
print("2. 掌握 Function Calling / Tools 模式")
print("3. 理解 RAG 架构")
print("4. 设计好的 Agent 工作流")
print("=" * 60)
