class verify:
    y=1234
    def __init__(self):
        self.pin=int(input("Enter the pin:"))
        if self.pin==self.y:
            print("Access granted")
        else:
            print("Access denied")   
objverify=verify()             

