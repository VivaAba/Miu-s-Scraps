# with open("names.txt", "a") as file:
#     file.write("\n26,Jhon,Mark,jhon.mark@gmail.com")

with open("names.txt", "r") as file:
    lines = file.readlines()
asd = []
for i in lines:
    number, name, surename, email = i.strip().split(",")
    print(number, name, surename, email)
    if name == "John" and surename == "Harris":
        asd.append('15,John,Harris,johnny.harris@gmail.com\n')
    else:
        asd.append(i)

with open("names.txt", "w") as file:
    for i in asd:
        if not i.startswith('09,Daniel,Moore'):
            file.write(i)
print(asd)