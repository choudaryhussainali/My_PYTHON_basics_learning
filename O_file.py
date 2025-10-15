# # file = open("demo.txt", "a+")
# # file.write("HUSSAIN ALI")


# with open("file.txt", "w+") as f:
#     f.write("Hi Everyone \n We are Learning File I/O \n Using Java \n I like Programming in Java ")

with open("file.txt", "r") as f:
    data = f.read()


new_data = data.lower().replace("java", "python")

print(new_data)


