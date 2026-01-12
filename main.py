# UPDATE
class MySet:
    def __init__(self):
        self.data = []

    def add(self, value):
        if value not in self.data:
            self.data.append(value)

    def update(self, other):
        for item in other.data:
            self.add(item)

    def show(self):
        print(self.data)

s1 = MySet()
s1.data = [1, 2, 3]

s2 = MySet()
s2.data = [3, 4, 5]

s1.update(s2)

s1.show()  
