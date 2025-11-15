matn = input("Matn kiriting: ")
with open("qosimjoja.txt", "w") as bruh:
    bruh.write(matn)

with open("qosimjoja.txt", "r") as f:
    matn = f.read()
print(matn.upper())
#3 chunmadim
