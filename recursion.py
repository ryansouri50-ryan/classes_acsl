def factorial(number:int):
  number=int(input("Number:")
  if not isinstance(number,int):
             raise TypeError("Invalid data type.")
  
  if number<=1:
    return 1
  return number*factorial(number-1)
  
