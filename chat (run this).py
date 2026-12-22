# copyright divingwhale103 on github inc. all rights reserved. all registered trademarks belong to their parent company
print("importing stuff and defining variables and functions......")
import os
import random
import time
swear = 0
def log(user, ai):
    with open("logs.txt", "a") as file:
        file.write(f"user: {user}\n")
        file.write(f"ai (kinda): {ai}\n")
def idk(answer):
    ans = ""
    for letter in answer:
        ans += letter
        print(f"ai (kinda): {ans}", end="\r")
        time.sleep(0.00999)
    print()
v = "v2.3.9"
msg = "message: press enter to continue"
greetingsuser = [
"hello",
"hi",
"hello!",
"hi!",
"hello there",
"hi there",
"hello there!",
"hi there!",
"greetings",
"wsg",
"wsp",
"yo",
"whats up?",
"what's up?",
"whats up",
"what's up",
"hey",
"hey!"
]
greetingsai = [
"hello there!",
"hi there!",
"hello!",
"hi!"
]
questionsusername = [
"whats your name?",
"whats your name",
"what is your name?",
"what is your name"
]
questionshayuser = [
"how are you?",
"how are you",
"how r u?",
"how r u"
]
answersshayai = [
"i'm doing great! what about you?",
"i'm good! what about you?",
"all systems are functional! what about you?",
"i'm good, thanks for asking! what about you?"
]
usersnamequestions = [
"whats my name",
"whats my name?",
"what is my name",
"what is my name?"
]
jokelist = [
"why did the chicken cross the road? because it wanted to go to the other side",
"when you have a pet computer, 'does it byte'",
"knock knock, whos there? cow, cow who? no cow moo",
"why was 6 afraid of 7? Because 7 ate 9",
"what do you call a fake noodle? an im-pasta"
]
questionsmadeuser = [
"who made you",
"who made you?",
"who is your creator",
"who is your creator?",
"who created you?",
"who created you",
"who is your owner",
"who is your owner?"
]
answersmadeai = [
"the brilliant ceo of divingwhale103 on github inc. (divingwhale103 on github) made me!",
"my owner is divingwhale103 on github!",
"my creator is divingwhale103 on github inc!",
"the smart minds made me at divingwhale103 on github inc!"
]
questionsparisuser = [
"whats the capital of france",
"whats the capital of france?",
"what is the capital of france",
"what is the capital of france?",
"can you tell me the capital of france",
"can you tell me the capital of france?",
"tell me the capital of france"
]
answersparisai = [
"the capital of france is paris!",
"the capital city of france is paris!",
"the beautiful capital of france is paris!"
]
questionslanguser = [
"what coding language were you made with",
"what coding language were you made with?",
"what coding language were you coded in",
"what coding language were you coded in?",
"what programming language were you made with",
"what programming language were you made with?",
"what programming language were you coded in",
"what programming language were you programmed in?",
"what programming language were you programmed in",
"what programming language were you coded in?",
"what were you coded in",
"what were you coded in?"
]
answerslangai = [
"i was coded in python!",
"i was made with python!",
"i was programmed in python!",
"i'm made with python and hopes and dreams!",
"my owner made me with python and hopes and dreams!"
]
questionsimgooduser = [
"im doing good",
"im doing good!",
"i'm doing good",
"i'm doing good!",
"im doing great",
"im doing great!",
"i'm doing great",
"i'm doing great!",
"im good",
"i'm good",
"i'm good!",
"im good!",
"im good too!",
"im good too",
"i'm good too",
"i'm good too!"
]
answersimgoodai = [
"that's great to hear!",
"that's amazing to hear!",
"that's good to hear!",
"nice!"
]
questionsthanksuser = [
"thanks!",
"thanks",
"thank you!",
"thank you",
"thanks.",
"thank you.",
"thx",
"thx.",
"thx!"
]
answersthanksai = [
"you are welcome!",
"your welcome!",
"no problem!"
]
questionspyuser = [
"whats python?",
"whats python",
"what is python?",
"what is python",
"tell me whats python",
"tell me what is python",
"can you tell me whats python?",
"can you tell me whats python",
"can you tell me what is python?",
"can you tell me what is python"
]
answerspyai = [
"python is a coding language! you can make anything with python, including games and tools!",
"python is a programming language!",
"python is the easiest coding language!"
]
sorryuser = [
"sorry!",
"sorry",
"my bad!",
"my bad",
"my apologies!",
"my apologies",
"apologies",
"apologies!",
"im sorry!",
"im sorry",
"i'm sorry!",
"i'm sorry",
"i am sorry!",
"i am sorry"
]
answerssorryai = [
"no need to apologize! i don't have any feelings, i'm just a script!",
"it's ok!",
"no problem! i don't have feelings"
]
byeuser = [
"goodbye!",
"goodbye.",
"goodbye",
"bye!",
"bye.",
"bye"
]
answersbyeai = [
"goodbye!",
"see you later!",
"bye bye!",
"bye!"
]
questionswhouser = [
"who are you?",
"who are you",
"can you tell me who are you?",
"can you tell me who are you"
]
answerswhoai = [
f"i'm ai (kinda)! version: {v}, made with python by divingwhale103 on github Inc!",
f"i'm just a chatbot named ai (kinda), version is {v}. by divingwhale103 on github Inc.",
f"i'm a project by divingwhale103 on github Inc! ver {v}!"
]
questionsramuser = [
"whats ram?",
"what is ram?",
"whats ram",
"what is ram",
"can you tell me what is ram?",
"can you tell me what is ram",
"can you tell me whats ram?",
"can you tell me whats ram",
"tell me whats ram",
"tell me what is ram",
]
answersramai = [
"ram (random access memory) is something a device uses to store temporary things!",
"ram is used by a device to store temporary things!",
"ram is something important used by a device!",
"ram is an important component for devices!"
]
questionscpuuser = [
"whats cpu",
"whats a cpu",
"whats a cpu?",
"whats cpu?",
"what is a cpu?",
"what is a cpu",
"can you tell me what is a cpu?",
"can you tell me what is a cpu",
"can you tell me whats cpu?",
"can you tell me whats cpu",
"can you tell me whats a cpu?",
"can you tell me whats a cpu",
"tell me whats a cpu",
"tell me what is a cpu",
"can you tell me what is cpu"
]
answerscpuai = [
"a cpu is the brain of a device! it handles everything",
"a cpu is the most important component in a device, its the brain of the device!",
"a cpu (central processing unit) is the brain of a device!"
]
questionsgpuuser = [
"whats gpu",
"whats a gpu",
"whats a gpu?",
"whats gpu?",
"what is a gpu",
"what is a gpu?",
"can you tell me what is a gpu?",
"can you tell me what is a gpu",
"can you tell me whats gpu",
"can you tell me whats gpu?",
"can you tell me what is gpu",
"can you tell me what is gpu?"
]
answersgpuai = [
"a gpu is an important component of a device that draws the screen on a device!",
"a gpu is a component that draws frames on a device",
"a gpu is used for drawing frames on a device, gaming and much more, the better the gpu, the better the performance!"
]
censor = [
    "fuck",
    "cunt",
    "bitch",
    "motherfucker",
    "motherfucking",
    "fucking",
    "ass",
    "nigger",
    "nigga",
    "whore"
]
questionswyduser = [
    "what are you doing?",
    "what are you doing",
    "wyd"
]
answerswydai = [
    "I'm just eating some ram while processing stuff on your pc!",
    "I'm making a response!",
    "Just munching on ram!"
]
questionsrealuser = [
    "are you real?",
    "are you real",
    "are you real or no?",
    "are you real or no"
]
answersrealai = [
    "No, I'm not real! I'm just a python script!",
    "Nope, I'm not real!",
    "No! I'm just a chatbot!"
]
questionssmartuser = [
    "are you smart?",
    "are you smart",
    "are you smart or stupid?",
    "are you smart or stupid",
    "are you smart or not?",
    "are you smart or not"
]
answerssmartai = [
    "Nope, I'm not smart! But you can call me smart if you want!",
    "No, I'm not smart!",
    "No, I'm not smart since I have literal hardcoded inputs and messages!",
    "Nope, I'm not smart!"
]
commands = [
"exit - closes the app",
"save - lets you save your name to the ai, type whats my name to view your saved name",
"joke - makes the ai tell you a joke",
"savereset - resets your name to nothing",
"version - shows the version and credits",
"history - shows history",
"clear - clears history"
]
master = (
    questionshayuser + questionsimgooduser + questionslanguser + questionsmadeuser + questionsparisuser + questionspyuser + questionsthanksuser
     + questionsusername + sorryuser + greetingsuser + questionsramuser + questionscpuuser + questionsgpuuser + questionswhouser + usersnamequestions
     + byeuser + questionswyduser + questionssmartuser
)
while True:
    os.system("cls" if os.name == "nt" else "clear")
    print("warning: hardcoded responses")
    print("message: type help to view commands")
    prompt = input("type your prompt here: ").strip().lower()
    prompt = prompt.lower()
    print("message: ai (kinda) is thinking...")
    if prompt in greetingsuser:
        messageaigreet = random.choice(greetingsai)
        idk(messageaigreet)
        log(prompt, messageaigreet)
        print(msg)
        input()
    elif prompt in questionsusername:
        ai = f"ai (kinda): my name is ai (kinda)! version: {v}"
        idk(ai)
        log(prompt, ai)
        print(msg)
        input()
    elif prompt in questionshayuser:
        messageaihay = random.choice(answersshayai)
        idk(messageaihay)
        log(prompt, messageaihay)
        print(msg)
        input()
    elif prompt == "exit":
        break
    elif prompt == "help":
        print("commands:")
        for command in commands:
            print(command)
        print(msg)
        input()
    elif prompt == "save":
        try:
            name = input("type your name to save: ")
            file = open(r"name\name.txt", "w")
            file.write(name)
            file.close()
            print("message: name saved successfully")
            print(msg)
            input()
        except FileNotFoundError:
            print("error: file not found, creating folder...")
            os.system("mkdir name")
            print("type save to save a username")
            print(msg)
            input()
    elif prompt in usersnamequestions:
        try:
            print("message: reading saved name...")
            file = open(r"name\name.txt", "r")
            name = file.read()
            file.close()
            if name.strip() == "":
                print("message: name is not saved")
                print(msg)
                input()
            else:
                ai = f"ai (kinda): your name is {name}!"
                idk(ai)
                log(prompt, ai)
                print(msg)
                input()
        except FileNotFoundError:
            print("error: file not found, creating folder...")
            os.system("mkdir name")
            file = open(r"name\name.txt", "w")
            file.close()
            print("message: type save to save a username")
            print(msg)
            input()
    elif prompt == "joke":
        messageaijoke = random.choice(jokelist)
        print(f"ai (kinda): {messageaijoke}")
        log(prompt, messageaijoke)
        print(msg)
        input()
    elif prompt == "savereset":
        try:
            print("message: overwriting save...")
            file = open(r"name\name.txt", "w")
            file.close()
            print("message: name reset done")
            print(msg)
            input()
        except FileNotFoundError:
            print("error: file not found, creating folder...")
            os.system("mkdir name")
            file = open(r"name\name.txt", "w")
            file.close()
            print("message: created folder")
            print(msg)
            input()
    elif prompt in questionsmadeuser:
        messageaimade = random.choice(answersmadeai)
        idk(messageaimade)
        log(prompt, messageaimade)
        print(msg)
        input()
    elif prompt in questionsparisuser:
        messageaiparis = random.choice(answersparisai)
        idk(messageaiparis)
        log(prompt, messageaiparis)
        print(msg)
        input()
    elif prompt in questionslanguser:
        messageailang = random.choice(answerslangai)
        idk(messageailang)
        log(prompt, messageailang)
        print(msg)
        input()
    elif prompt == "version":
        print(f"message: version {v}")
        print("message: this script belongs to divingwhale103 on github Inc. All Rights Reserved!")
        print("message: Copyright divingwhale103 on github Inc.")
        print(msg)
        input()
    elif prompt in questionsimgooduser:
        messageaiimgood = random.choice(answersimgoodai)
        idk(messageaiimgood)
        log(prompt, messageaiimgood)
        print(msg)
        input()
    elif prompt in questionsthanksuser:
        messageaithanks = random.choice(answersthanksai)
        idk(messageaithanks)
        log(prompt, messageaithanks)
        print(msg)
        input()
    elif prompt in questionspyuser:
        messageaipy = random.choice(answerspyai)
        idk(messageaipy)
        log(prompt, messageaipy)
        print(msg)
        input()
    elif prompt in sorryuser:
        messageaisorry = random.choice(answerssorryai)
        idk(messageaisorry)
        log(prompt, messageaisorry)
        print(msg)
        input()
    elif prompt.strip() == "":
        ai = "ai (kinda): you submitted a blank message!"
        idk(ai)
        log(prompt, ai)
        print(msg)
        input()
    elif prompt in byeuser:
        messageaibye = random.choice(answersbyeai)
        idk(messageaibye)
        log(prompt, messageaibye)
        print(msg)
        input()
    elif prompt == "history":
        try:
            with open("logs.txt", "r") as file:
                hist = file.read()
            print("message: history:")
            print(hist)
            print()
            print(msg)
            input()
        except FileNotFoundError:
            print("error: the log file was not found, please run the clear history command to make the file")
            print(msg)
            input()
    elif prompt == "clear":
        file = open("logs.txt", "w")
        file.close()
        print("message: successfully cleared history file")
        print(msg)
        input()
    elif prompt in questionswhouser:
        messageaiwho = random.choice(answerswhoai)
        idk(messageaiwho)
        log(prompt, messageaiwho)
        print(msg)
        input()
    elif prompt in questionsramuser:
        messageairam = random.choice(answersramai)
        idk(messageairam)
        log(prompt, messageairam)
        print(msg)
        input()
    elif prompt in questionscpuuser:
        messageaicpu = random.choice(answerscpuai)
        idk(messageaicpu)
        log(prompt, messageaicpu)
        print(msg)
        input()
    elif prompt in questionsgpuuser:
        messageaigpu = random.choice(answersgpuai)
        idk(messageaigpu)
        log(prompt, messageaigpu)
        print(msg)
        input()
    elif prompt in questionswyduser:
        messageaiwyd = random.choice(answerswydai)
        idk(messageaiwyd)
        log(prompt, messageaiwyd)
        print(msg)
        input()
    elif prompt in questionsrealuser:
        messageaireal = random.choice(answersrealai)
        idk(messageaireal)
        log(prompt, messageaiwyd)
        print(msg)
        input()
    elif prompt in questionssmartuser:
        messageaismart = random.choice(answerssmartai)
        idk(messageaismart)
        log(prompt, messageaismart)
        print(msg)
        input()
    else:
        for swearword in censor:
            if swearword in prompt:
                if swear > 2:
                    input("warning: user sweared more than 3 times, press enter to exit")
                    exit()
                else:
                    swear += 1
                    input("warning: swearing detected")
        found = False
        for trigger in master:
            if prompt in trigger and len(prompt) > 2:
                found = True
                ai = f"ai (kinda): i don't understand '{prompt}', did you mean '{trigger}'?"
                idk(ai)
                log(prompt, ai)
                print(msg)
                input()
                break
        if not found:
            ai = "ai (kinda): i do not understand that yet"
            idk(ai)
            log(prompt, ai)
            print(msg)
            input()