"""
CipherQuest - Secret Code Encoder/Decoder Game
A Python program that translates messages into secret code and back.
Author: Palak Verma

"""
# Coding Rules:
# - Words with 3+ characters: move first letter to end, add 3 random chars on both sides
# - Words with <3 characters: simply reverse them

# Decoding Rules:
# - Words with <3 characters: reverse them
# - Words with 3+ characters: remove 3 chars from both ends, move last letter to beginning

import random
import string
def coding(message):

    """Encodes message into secret code"""

    words = message.split()
    coded_words = []

    for word in words:
        if len(word)<3:
            coded_word = word[::-1]
            
        else:
            new_word = word[1:] + word[0]
            random_start=''.join(random.choice(string.ascii_lowercase) for _ in range(3))
            random_end = ''.join(random.choice(string.ascii_lowercase) for _ in range(3))
            coded_word = random_start+ new_word +random_end
        coded_words.append(coded_word)
    return' '.join(coded_words)

def decoding(message):

    """Decodes secret code back to original message"""

    original_words = message.split()
    decoded_words= []
    for word in original_words:
        if len(word)<3:
            decoded_word = word[::-1]
        else:
            word = word[3:]
            word = word[:-3]
            decoded_word = word[-1] + word[:-1]
        decoded_words.append(decoded_word)
    return' '.join(decoded_words)


while True:
    print("=======================")
    print("    GAME START...")
    print("=======================")

    print("What you wants to do?")
    print("1.Code - Message ko secret code mein convert karo")
    print("2.Decode - Secret code ko normal message mein convert karo")
    print("Exit -Program band karo")
    choice = input("apni choice enter kariye (1/2/3): ")
    if choice == "1":
        message = input("Write your message please: ")
        coded_msg = coding(message)
        print(f"Apka coded message : {coded_msg}")
    elif choice == "2":
        message = input("Write your coded message: ")
        decoded_msg = decoding(message)
        print(f"Apka decoded message : {decoded_msg}")
    elif choice == "3" :
        ans= input("Are you really want to exit?(Yes/No)")
        if ans =="Yes":
            print("Okay bye👋")
            break
        else:
            print("Okay continue please...")
        
    else:
        print("You choose wrong options! please choose :1 , 2 or 3")