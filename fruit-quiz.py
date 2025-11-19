import random
class fruit:
        def __init__(self):
            self.fruit = {'red':'apple', 'yellow':'banana', 'green':'guava', 'blue':'blueberry', 'orange':'orange'
                          , 'black':'blackberry'}
            
        def quiz(self):
              while(True):
                    colour, fruit = random.choice(list(self.fruit.items()))
                    print("What is the colour of the", fruit)
                    answer = input()
                    if answer.lower() == colour:
                        print("Your answer is right")
                    else:
                          print("You got it wrong")
                    option = int(input("Enter 0 if you want to continue else enter 1"))
                    if (option):
                          break
print("Welcome to the fruit quiz")
a = fruit()
a.quiz()
                    
