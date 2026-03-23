"""
练习 2: 类与对象
完成下面的类
"""


class BankAccount:
    """银行账户类"""
    
    def __init__(self, owner: str, initial_balance: float = 0):
        # TODO: 初始化账户
        pass
    
    def deposit(self, amount: float):
        """存款"""
        # TODO: 实现存款逻辑
        pass
    
    def withdraw(self, amount: float) -> bool:
        """取款，余额不足返回 False"""
        # TODO: 实现取款逻辑
        pass
    
    def get_balance(self) -> float:
        """获取余额"""
        # TODO: 返回余额
        pass
    
    def get_transaction_history(self) -> list:
        """获取交易记录"""
        # TODO: 返回交易记录列表
        pass


class SavingsAccount(BankAccount):
    """储蓄账户 - 继承 BankAccount"""
    
    def __init__(self, owner: str, initial_balance: float = 0, interest_rate: float = 0.02):
        # TODO: 调用父类构造方法，设置利率
        pass
    
    def apply_interest(self):
        """应用利息"""
        # TODO: 计算并添加利息
        pass
