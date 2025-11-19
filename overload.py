class Operators:

    def __init__(self, x):
        self.x = x
    def __lt__(self, second):
        if self.x < second.x:
            return self.x, 'is lesser than', second.x
        elif self.x == second.x:
            return self.x, 'is equal to', second.x
        else:
            return self.x, 'is greater than', second.x
    def __eq__(self, second):
        if self.x == second.x:
            return self.x, 'is equal to', second.x
        else:
            return self.x, 'is not equal to', second.x
        
obj1 = Operators(2)
obj2 = Operators(2)
print(obj1<obj2)
print(obj1==obj2)

