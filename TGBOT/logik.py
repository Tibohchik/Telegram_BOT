import random

def password(x=8):
    s=""
    alph = "0123456789zxcvbnmasdfghjklqwertyuiop"
    for i in range(x):
        s+=random.choice(alph)

    return s