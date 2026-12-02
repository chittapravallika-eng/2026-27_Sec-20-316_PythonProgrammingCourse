filename = "sample.txt"
with open(filename, "r") as file:
    content = file.read()
content = content.replace("Python", "Java")
with open(filename, "w") as file:
    file.write(content)
print("Word replaced successfully")