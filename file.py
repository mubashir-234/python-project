with open("data.txt","r+") as file:
    file.write("\n this is fourth line")
    data=file.read()
    print(data)
