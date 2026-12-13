#Functions in python are simple and useful because they can be reused anywhere,
#Line 3 is how to create a function. :str is a typehint which helps the editor know what type of data that variable should be. In this case, it shows the name parameter is supposed to be a string
#->str shows that the function is supposed to return a string data type.
def say_hello(name:str)->str:
  #The if statement below checks if name is a string, if not, it automatically raises an error. You can explicitly make the editor raise an error!
  if not isinstance(name,str):
    raise TypeError
  return f"Hello {name}, it is great to meet you!"
#Task: play around with the function by this syntax print(say_hello(name))
#Challenge: Code your own function that takes in two numbers and returns an expression in the form of (a*b)-b. 
#SUPER CHALLENGE: Code a function that iterates over a list and finds the greatest value.
print(say_hello("Ryan")) #What would this return
print(say_hello(50)) #How about this?

