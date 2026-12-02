with open("sample.txt", "r") as file:
    content = file.read()
print("Lines:", len(content.splitlines()))
print("Words:", len(content.split()))
print("Characters:", len(content))