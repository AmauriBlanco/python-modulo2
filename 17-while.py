moviesList = ["Titanic", "The GodFather", "Inception", "Matrix"]

index = 0
print(len(moviesList))

while index < len(moviesList):
    print(moviesList[index])
    index +=1

index = 0
while index < len(moviesList):
    if moviesList[index] == "Inception":
        break
    print(moviesList[index])
    index +=1

index = 0
while index < len(moviesList):
    if moviesList[index] == "Inception":
        index +=1
        continue
    print(moviesList[index])
    index +=1