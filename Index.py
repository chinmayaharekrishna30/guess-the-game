import random

easy_words = ["apple","banana","tiger"]
medium_words = ["python","java","sql"]
hard_words = ["mobile","laptop","computer"]

print ("welcome to password guessing game")
print ("choose difficulty level:easy,medium,hard")

level = input("enter diffeculty:"). lower ()
if level =="easy":
    select = random.choice(easy_words)
elif level =="medium":
    select =random.choices(medium_words)
elif level =="hard":
    select=random.choice(hard_words)
else : 
    print("invalid choice default to easy level") 
    select = random.choice(easy_words)

attempts =0
print ("guess the password")      
while True:
    guess =input("enter your guess:").lower()
    attempts += 1

    if guess ==select:
        print("congratulation you guessed it in {attempt} attempt.")
        break

    hint = ""
    for i in range (len(select)):
        if i < len (guess) and guess [i] == select[i]:
            hint += guess[i]
        else:
            hint +=""
    print ("hints:",hint)
    print ("game over ")      

    