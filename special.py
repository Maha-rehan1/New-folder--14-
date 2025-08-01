class point:
    def __init__(self,x,y):
        self.x = x 
        self.y = y 
    def __str__(self):
        return "({0},{1})".format(self.x,self.y)
    def __lt__(self,other):
        if self.x<other.x and self.y<other.y:
            return "first object is less than the second one"
        elif(self.x>other.x and self.y> other.y):
            return "first object is greater than the second one"
        else:
            return "none of the object are greater or less than the other one"
ob = point(7,10)
print(ob)
ob2 = point(0,0)
print(ob2)
print(ob<ob2)


