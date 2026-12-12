numbers=[1,2,3,4,5,6]
square={}
for x in range(len(numbers)):
    square[x]=numbers[x]**2
for key,value in square.items():
    print("the square of ",key,"is:",value)

# using dictionary comprehension
print("using dictionary")
square2={x:x*x for x in numbers}
for key,value in square2.items():
    print("the square of ",key,"is:",value)
