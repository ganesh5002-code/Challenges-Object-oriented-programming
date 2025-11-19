class Roman:

    def __init__(self, number=None):
        self.number = number
    def compute(self):
        if self.number is None:
            self.number = int(input("Enter a number less than 4000: "))

        if self.number >= 4000 or self.number <= 0:
            print("This is invalid, type a number between 1 and 3999")
            return None

        roman_map = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]

        result = ""
        num = self.number

        for value, symbol in roman_map:
            while num >= value:
                result += symbol
                num -= value
        return result

conversion = Roman()
print((conversion.compute()))
