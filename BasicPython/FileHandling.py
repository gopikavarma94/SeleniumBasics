file_path="C:/Users/Admin/Desktop/Hi.txt"
f=open(file_path,"w+")
f.write("Hello World")
f.write("\nGood Morning")
for line in f:
    print(line.strip())

f.close()
f=open("Doc.txt","r+")
for line in f:
    print(line.strip())
f.write("Hi")
f.close()

f=open("Doc.txt","a")
f.write("\nHow are you")
f.close()
