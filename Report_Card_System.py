topper_name=" "
topper_percentage=0

while True:
  n=input("Enter your name: ")

  English_marks=int(input("Enter your English marks: "))
  while English_marks<0 or English_marks>100:
   English_marks=int(input("Invalid! Enter English marks(0-100): "))

  Maths_marks=int(input("Enter your Maths marks: "))
  while Maths_marks<0 or Maths_marks>100:
   Maths_marks=int(input("Invalid! Enter Maths marks(0-100): "))

  Marathi_marks=int(input("Enter your Marathi marks: "))
  while Marathi_marks<0 or Marathi_marks>100:
   Marathi_marks=int(input("Invalid! Enter Marathi marks(0-100): "))

  Science_marks=int(input("Enter your Science marks: "))
  while Science_marks<0 or Science_marks>100:
   Science_marks=int(input("Invalid! Enter Science marks(0-100): "))

  History_marks=int(input("Enter your History marks: "))
  while History_marks<0 or History_marks>100:
   History_marks=int(input("Invalid! Enter History marks(0-100): "))

  total_marks=(English_marks+Maths_marks+Science_marks+Marathi_marks+History_marks)
  percentage=(total_marks/500)*100

  print("\n--------- REPORT CARD ---------")
  print("Name       :", n)
  print("Total      :", total_marks, "/ 500")
  print(f"Percentage : {percentage:.2f}%")

  if(English_marks<40 or Maths_marks<40 or Science_marks<40 or Marathi_marks<40 or History_marks<40):
   print("Grade Status:F")
   print("Result:FAIL")
  else:
   if(percentage>=90):
     print("Grade Status:A+")
   elif(percentage>=80):
     print("Grade Status:A")
   elif(percentage>=70):
     print("Grade Status:B+")
   elif(percentage>=60):
     print("Grade Status:B")
   elif(percentage>=50):
     print("Grade Status:C+")
   elif(percentage>=40):
     print("Grade Status:D")
   else:
     print("Grade Status:Fail")
  
  print("Result: pass")
  if percentage>topper_percentage:
    topper_percentage=topper_percentage
    topper_name=n

  print("-------------------------------")

  choice=input("Do you want to add another student?(y/n): ")
  if choice.lower()!='y':
    break
  
print("\n🏆 CLASS TOPPER 🏆")
print("Name:",topper_name)
print(f"Percentage:{topper_percentage:.2f}%")
  




