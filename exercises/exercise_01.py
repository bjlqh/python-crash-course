"""
练习 1: 数据处理器
完成下面的函数
"""
import json


def process_scores(input_file: str, output_file: str):
    """
    读取 CSV 文件，计算统计信息，输出 JSON
    
    CSV 格式:
    name,score
    Alice,85
    Bob,92
    
    输出 JSON 格式:
    {
        "count": 2,
        "average": 88.5,
        "max": 92,
        "min": 85
    }
    """
    # TODO: 实现这个函数
    pass


def filter_users(users: list, min_age: int) -> list:
    """
    过滤年龄大于等于 min_age 的用户
    
    users: [{"name": "Alice", "age": 25}, ...]
    返回: 符合条件的用户列表
    """
    # TODO: 使用列表推导式实现
    pass


def group_by_city(users: list) -> dict:
    """
    按城市分组用户
    
    users: [{"name": "Alice", "city": "Beijing"}, ...]
    返回: {"Beijing": ["Alice", "Bob"], "Shanghai": ["Carol"]}
    """
    # TODO: 使用字典实现
    pass
