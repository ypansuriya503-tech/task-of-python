#TASK:-1
"""
Name=input("what your good name dear?")
Age=int(input("how old are you?"))
City=input("which city are you from")
Favourite_language=input("which language would you like to proceed?")

print("name=",Name)
print("age=",Age)
print("city=",City)
print("language=",Favourite_language) 

#birth year

current_year=2026

birth_year=current_year-Age

print("birth_year=",birth_year)

if Age>=18:
 print("you are able to syudy in python")
else:
  print("you are not able to syudy in python")


#TASK:-2

num1=float(input("enter first number"))
num2=float(input("enter second number"))

print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")

choice=int(input("enter your choice"))

if choice==1:
    print("addition",num1+num2)
elif choice==2:
    print("subtraction",num1-num2)
elif choice==3:
    print("multiplication",num1*num2)
elif choice==4:
    if num2!=0:
        print("division",num1/num2)
    else:
        print("cannot divide by zero")
else:
    print("invalid choice")


#TASK:-3    

name=input("whats uour good name dear?")

python=float(input("enter your python marks"))
css=float(input("enter your css marks"))
html=float(input("enter your html marks"))
sql=float(input("enter your sql marks"))
java=float(input("enter your java marks"))
if (0 <= python <= 100 and
    0 <= css <= 100 and
    0 <= html <= 100 and
    0 <= sql <= 100 and
    0 <= java <= 100):
 

  print("python=",python)
  print("css=",css)
  print(" html=",html)
  print("sql=",sql)
  print("java=",java)

  total_marks=500
  total_subjact=5
  obianted_marks=(python+css+html+sql+java)
  percentage=(obianted_marks/total_marks)*100
  average=(obianted_marks/total_subjact)


  print("obianted_marks=",obianted_marks)
  print("percentage=",percentage)
  print("average=",average)

  if percentage>=80:
      print("Grade:A")
  elif percentage>=60:
      print("Grade:B")
  elif percentage>=50:
      print("Grade:C")
  elif percentage>=33:
      print("Grade:D")
  else:
      print("Fail")
else:
     print("ivalid marks")

  
#TASK:-4

num=int(input("plese select a number"))

if num>0:
  print("your selected number is positive")
elif num<0:
  print("your selected number is negative")
else:
  print("your selected number is zero")

if num%2==0:
  print("your selected number is even")
else:
  print("your selected number is odd")

for i in range(1,11):
    print(num, "x", i, "=", num * i)
 
#TASK:-5

num=int(input("enter a number"))
end=int(input("enter a ending multiplier numer"))

for i in range(1,end,+1):
  print(f"{num} x {i} = {num * i}")
"""
#TASK:-6










  
