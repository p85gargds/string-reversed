#creatinng class :
class IOString:
    #constructer to set default value of string
    def __init__(self):
        self.str1 = ""
        #function to get input froom user
    def getString(self):
        self.str1 = input("Enter a string : ")
        #function to print the string in reverse
    def printString(self):
        print("Reverse of the given string:" , self.str1[::-1])
    #creating object
str1 = IOString()
#calling the functions
str1.getString()
str1.printString()