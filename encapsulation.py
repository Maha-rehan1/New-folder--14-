class student:
    __school = "BMI"
    def __display(self):
        print("i am inside the student class")
    def getschool(self):
        print("the name of the school is",student.__school)
        student.__display(self)
ob = student() 
ob.getschool()
