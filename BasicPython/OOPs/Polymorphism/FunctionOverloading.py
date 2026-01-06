class Greet:
    def welcome(self,name=None):
        if name:
            print("Hello",name)
        else:
            print("Hello")
hello=Greet()
hello.welcome("Gopika")
hello.welcome()