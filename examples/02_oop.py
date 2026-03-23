"""
Python 面向对象示例
运行: python examples/02_oop.py
"""


class Person:
    """人类 - 基类"""
    species = "Homo sapiens"
    
    def __init__(self, name, age):
        self.name = name
        self._age = age
    
    def introduce(self):
        return f"I'm {self.name}, {self._age} years old"
    
    @classmethod
    def create_anonymous(cls):
        return cls("Anonymous", 0)
    
    @staticmethod
    def is_adult(age):
        return age >= 18
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value


class Student(Person):
    """学生类 - 继承 Person"""
    
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self._courses = []
    
    def introduce(self):
        base = super().introduce()
        return f"{base}, ID: {self.student_id}"
    
    def enroll(self, course):
        self._courses.append(course)
    
    @property
    def courses(self):
        return self._courses.copy()


# ========== 演示 ==========
if __name__ == "__main__":
    print("=" * 50)
    print("面向对象示例")
    print("=" * 50)
    
    # 创建对象
    alice = Student("Alice", 20, "S001")
    print(alice.introduce())
    
    # 类方法
    anon = Person.create_anonymous()
    print(f"Anonymous: {anon.name}")
    
    # 静态方法
    print(f"Is 20 adult? {Person.is_adult(20)}")
    print(f"Is 16 adult? {Person.is_adult(16)}")
    
    # property
    print(f"Alice age: {alice.age}")
    alice.age = 21
    print(f"New age: {alice.age}")
    
    # 方法
    alice.enroll("Python")
    alice.enroll("AI")
    print(f"Courses: {alice.courses}")
    
    # 类型检查
    print(f"Is Student? {isinstance(alice, Student)}")
    print(f"Is Person? {isinstance(alice, Person)}")
