class calculator:
    @staticmethod
    def __add__(self, a, b):
        return a + b
    
    @staticmethod
    def __sub__(self, a, b):
        return a - b
    
    @staticmethod
    def __multiply__(self, a, b):
        return a * b
    
    @staticmethod
    def __divide__(self, a, b):
        return a / b
    
print("Addition:", calculator.__add__(None, 5, 3))
print("Subtraction:", calculator.__sub__(None, 5, 3))
print("Multiplication:", calculator.__multiply__(None, 5, 3))
print("Division:", calculator.__divide__(None, 5, 3))