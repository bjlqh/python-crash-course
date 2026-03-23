"""
练习测试
运行: python -m pytest exercises/test_exercises.py -v
"""
import pytest
import json
import os
from pathlib import Path

# 导入练习模块
from exercises.exercise_01 import process_scores, filter_users, group_by_city
from exercises.exercise_02 import BankAccount, SavingsAccount


class TestExercise01:
    """测试练习 1"""
    
    def test_process_scores(self, tmp_path):
        # 创建测试 CSV
        csv_file = tmp_path / "scores.csv"
        csv_file.write_text("name,score\nAlice,85\nBob,92\nCarol,78\n")
        
        output_file = tmp_path / "result.json"
        process_scores(str(csv_file), str(output_file))
        
        # 验证结果
        result = json.loads(output_file.read_text())
        assert result["count"] == 3
        assert result["average"] == 85.0
        assert result["max"] == 92
        assert result["min"] == 78
    
    def test_filter_users(self):
        users = [
            {"name": "Alice", "age": 25},
            {"name": "Bob", "age": 17},
            {"name": "Carol", "age": 30},
        ]
        result = filter_users(users, 18)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["name"] == "Carol"
    
    def test_group_by_city(self):
        users = [
            {"name": "Alice", "city": "Beijing"},
            {"name": "Bob", "city": "Beijing"},
            {"name": "Carol", "city": "Shanghai"},
        ]
        result = group_by_city(users)
        assert result["Beijing"] == ["Alice", "Bob"]
        assert result["Shanghai"] == ["Carol"]


class TestExercise02:
    """测试练习 2"""
    
    def test_bank_account_deposit(self):
        account = BankAccount("Alice", 100)
        account.deposit(50)
        assert account.get_balance() == 150
    
    def test_bank_account_withdraw(self):
        account = BankAccount("Bob", 100)
        assert account.withdraw(30) is True
        assert account.get_balance() == 70
        assert account.withdraw(100) is False  # 余额不足
    
    def test_bank_account_transaction_history(self):
        account = BankAccount("Carol", 100)
        account.deposit(50)
        account.withdraw(30)
        history = account.get_transaction_history()
        assert len(history) == 3  # 初始 + 存款 + 取款
    
    def test_savings_account_interest(self):
        account = SavingsAccount("Dave", 1000, 0.05)
        account.apply_interest()
        assert account.get_balance() == 1050


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
