import random
import time

words = [
    "apple", "bridge", "cloud", "danger", "eagle", "forest", "giant", "house", "insect", "joker",
    "kite", "lemon", "music", "night", "ocean", "paper", "queen", "river", "snake", "tiger",
    "umbrella", "violin", "water", "xylophone", "yacht", "anchor", "bottle", "candle", "dream", "engine",
    "feather", "ghost", "hammer", "island", "jewel", "knife", "ladder", "mirror", "needle", "onion",
    "pillow", "quiet", "radio", "spoon", "train", "uncle", "valley", "window", "world", "yellow",
    "actor", "bread", "chair", "dance", "earth", "flame", "grape", "heart", "image", "juice",
    "key", "lamp", "money", "nurse", "orange", "paint", "quick", "rose", "shoe", "table",
    "voice", "watch", "youth", "zone", "zoo", "alarm", "brick", "clock", "drum", "elbow",
    "flag", "glove", "honey", "iron", "jelly", "knot", "leaf", "moon", "note", "oven",
    "pizza", "quilt", "road", "star", "tree", "unit", "vase", "wheel", "yard", "zipper"
]
wrd = 10
sntnc = ""

def accuracy():
    real = ""
    user = ""
    acc = 0

    for i in sntnc:
        real += i
    for j in send:
        user += j

    real = list(real)
    user = list(user)

    for i in range(min(len(user), len(real))):
        if real[i] == user[i]:
            acc += 1
        else:
            acc += 0

    accy = (acc/len(real)) * 100
    print("accuracy:", accy, "%")

while True:
    sntnc = ""

    for _ in range(10):
        sntnc += words[random.randint(0,99)] + " "
    print("You have to type this: \n", sntnc)
    ready = input("Press enter when ready")
    ts = time.time()
    send = input("start typing: \n")
    te = time.time()
    minutes = (te - ts)/60
    
    if len(send.split()) == 10:
        print("your wpm:", int(wrd/minutes))
        accuracy()
    else:
        print("input all the words")

    try: 
        ask = int(input('''\nWant to try again?
                        press 1 if yes
                        press anything else if no\n'''))
        if ask != 1:
            break
                  
    except ValueError:
        break
