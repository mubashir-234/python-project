# numbers=[1,2,3,4,5,6,7,8,9]

# # using list comprehension
# newnumbers=[x**3 for x in numbers if x%2==0]
# print("using list comprehension:",newnumbers)

# newnumbers2=[]

# for x in range(len(numbers)):
#     if numbers[x] % 2 == 0:
#         newnumbers2.append(numbers[x]**3)
# print("using loop:",newnumbers2)

# x=[1,2,3]
# x.append(4)
# print(x)
# x.append(5)
# print(x)
# x.extend([6,7])
# print(x)
# x=(10,20,30)
# x[0]=100
# print(x)
# x=(40,50,60)
# print(x)

student={
    "student1":
    {
        "name":"Mubashir",
        "last name":"Khan",
        "age":20,
        "height":5.9
    },
    "student2":
    {
      "name":"Ali",
             "last name":"raza",
             "age":24,
             "height":6   
    }
}

# student["student1"]["full name"]="Mubashir Ahmed Khan"
# student["student2"]["full name"]="Zahid Ahmed Khan"
# for key,value in student.items():
#     print("\n",key)
#     for k,v in value.items():
#         print("the",k,"is:",v)
# student["full name"]="john doe"
# for key,value in student.items():
#     print("the",key,"is:",value)

student={3,2,1,6,7}
print(student)
student.update({4,5})
print(student)
student.update({8,9,10,11,12})
print(student)

students=("mubashir","ahmed",34)
for a in range(len(students)):
    print(students[a])
