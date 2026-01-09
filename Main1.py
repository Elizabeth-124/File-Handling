#f=open("data.txt","w")
#f.write("This is a new file")
#f.close()

#using with
with open("data.txt","w") as f:
    f.write("This file is opened using the with statement")

#using read statement
with open("data.txt","r") as f:
    content=f.read()
print("CONTENT IN THE FILE IS /n")
print (content)

#using append mode
with open("data.txt","a") as f:
    f.write("\nThis is a new line appended to the file")

with open("data.txt","r") as f:
    content=f.read()
print("CONTENT IN THE FILE IS /n")
print (content)