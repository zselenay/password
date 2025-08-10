# -*- coding: utf-8 -*-
"""
It generates a random password for the user.

Length and character type can be selected.

It provides a password reminder.

Analyzes password difficulty level

"""

import random
import string
from datetime import datetime
password=[]

def password_creation(low,num,up,punc,number):
    """creates a random passwrod for the user"""
    global password
    n=0
    password=[]
    if low=="yes":
        password.append(random.choice(string.ascii_lowercase))
        n+=1
    if num=="yes":
        password.append(random.choice(string.digits))
        n+=1
    if up=="yes":
        password.append(random.choice(string.ascii_uppercase))
        n+=1
    if punc=="yes":
        password.append(random.choice(string.punctuation))
        n+=1
    if n>number:
        print("You entered more characters than the specified password length.\n")
        return
    for x in range(number-n):
        choice=random.randint(1,4)
        match choice:
            case 1:
                password.append(random.choice(string.ascii_lowercase))
                
            case 2:
                password.append(random.choice(string.ascii_uppercase))
                
            case 3:
                password.append(random.choice(string.digits))
                
            case 4:
                password.append(random.choice(string.punctuation))
                
    random.shuffle(password)

        
    return ''.join(password)

def password_strength(low,num,up,punc,number):
    """analyze password strength"""
    score=0
    if number>8:
        score+=1
    if low=="yes":
        score+=1
    if num=="yes":
        score+=1
    if up=="yes":
        score+=1
    if punc=="yes":
        score+=1
    if 0<score and score<=2:
        print("your password is weak \n")
    if 2<score and score<=4:
        print("your password is average \n")
    if 5<=score:
        print("your password is strong \n")
    


def main():
    """main function"""
    passw=[]
    rem=[]

    while True:
        number=int(input("how many characters do you want your password to consist of?:\n ").strip())
        if number<=0:
            print("please write again\n")
            continue
        break

    length=int(input("how many password do you want?:\n ").strip())
    #character selection
    low=input("do you want lowercase characters in your password? (yes/no):\n ").strip()
    num=input("do you want numbers in your password? (yes/no):\n ").strip()
    up=input("do you want uppercase characters in your password? (yes/no):\n ").strip()
    punc=input("Do you want punctuation marks in your password? (yes/no):\n ").strip()
    for x in range(length):
        passw.append (password_creation(low,num,up,punc,number))

    password_strength(low,num,up,punc,number)
    for x in range(length):
        print(f"your password is:{passw[x]}\n")

    reminder=input("do you want to add reminder:(yes/no:)\n ").strip()
    if reminder=="yes":
        for x in range(length):
            rem.append(input("write your reminder: \n").strip())
        
    now=datetime.now()
    tarih_saat_str = now.strftime("%Y-%m-%d %H:%M:%S")
    for x in range(length):
        if reminder=="yes":
            print(f"your password:{passw[x]}-->{rem[x]} === {tarih_saat_str}\n")
        else:
            print(f"your password:{passw[x]} === {tarih_saat_str}\n")
if __name__ == "__main__":
    main()    
    
    





    



    
    
