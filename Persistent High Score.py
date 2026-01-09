try:
    with open("highscore.txt","r") as f:
        content=f.read().strip()
        if content == "":
            high_score=0
        else:
            high_score=int(content)
        print(f"Your current high score is: {high_score}")
except FileNotFoundError:
    high_score=0
    print("No high score yet")
new_score=int(input("Enter your new score: "))
if new_score > high_score:
    print(f"Your new high score is {new_score}")
    with open ("highscore.txt","w") as f:
        f.write(str(new_score))
else:
    print("No record broken.")


    