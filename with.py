# with open("demo.txt", "r") as f:
#     data = f.read()
#     print(data)

# with open("demo.txt", "r+") as f:
#     f.write("YOu")


with open("demo.txt", "r") as f:
    data = f.read()
    print(data)

# num = ""
# for i in range(len(data)):
#     if (data[i]) == ",":
#         print(int(num))
#         num = ""

#     else:
#         num += data[i]
count = 0
num = data.split(",")
print(num)

for val in num:
    if (int(val)%2 == 0):
        count += 1

print(count)
 