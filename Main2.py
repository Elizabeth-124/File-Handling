with open("Student.txt","w") as f:
    f.write("STUDENT DETAILS")

with open("Student.txt","a") as f:
    f.write("\nStudent 1: Jason\n Student 2: Amy\n Student 3: Max\n Student 4: Sophie\n Student 5: Hanna")

with open("Student.txt","r") as f:
    content=f.read()
print(content)