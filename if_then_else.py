#If statement
#If the condition is true, then the code under executes

number:int=input("Enter a number")
if number>3:
  print("This number is greater than 3")
#Question: Make a statement about how the code from lines 4-7 works
#Elif statement
#Same properties as if statement but is always after and executes if the if statement is false
elif number>5:
  print("This number is greater than 5")
#Else statement
#If all if and elif statements are false. Else statement runs.
else:
  print("I dont know the number")

#Task: Build a script that has if, elif, and else statement.
#Challenge: What does this code run. Copy the code and add print(check_score(203))
def check_score(score:int)->str:
  if score>100 or score==100:
    print("Bronze")
  elif 200=>score>100:
    print("Silver")
  else:
    print("Gold")
    
    
    

  
