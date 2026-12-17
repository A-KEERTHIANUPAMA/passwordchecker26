import getpass
import string
import sys

MIN_PWD_LGT = 12
MIN_ACCEPT_LGT = 8
MAX_RUN = 2

with open ('10k-most-common.txt', 'r') as f:
    common = f.read().splitlines()

#to determine consecutive character repeats
def longest_run(password):
    "The length of the longest repeated character (consecutively)"
    longest = current = 0
    previous = None
    for char in password:
        current = current + 1 if char == previous else 1
        longest = max (longest, current)
        previous = char
    return longest

######actual scoring and rules for the score
def evaluate(password):
    checks = [
        (len(password) >= MIN_PWD_LGT, f"Make the password longer... PLEASE :P"),
        (any(c.islower() for c in password), "I don't see any lowercase letters!!! WEAK!! "),
        (any(c.isupper() for c in password), "No Uppercase letters? Really??"),
        (any(c.isdigit() for c in password), "Add some digits man!!"),
        (any(not c.isalnum() for c in password), "Where are the special characters? I don't see them"),
        (longest_run(password) <= MAX_RUN, f"DO NOT repeat a character more than {MAX_RUN} times in a row, because thats what YOU did")
    ]
    score = sum(passed for passed, _ in checks)
    advice = [message for passed, message in checks if not passed]
    found = password in common

    if found:
        print(" WOW!!! Making yourself an easy target huh? Your password is a commonly used password. Change it")
        sys.exit()
    if len(password) < MIN_ACCEPT_LGT or score <= 3:
        label = "WEAK PASSWORD :("
    elif score == len(checks):
        label = "WELL DONE! YOUR PASSWORD IS STRONG!!"
    else:
        label = "MEH.. YOUR PASSWORD IS ALRIGHT :|"
    return label, score, len(checks), advice

def main():
    try:
        password = getpass.getpass("You may enter your password. Lets see how strong it is!!! \n")
    except (EOFError, KeyboardInterrupt):
        sys.exit("\n Cancelled")

    label, score, total, advice = evaluate(password)
    print("You really trust a random python script with your password?")
    print("Anyway..")
    print(f"VERDICT: {label} score: {score}/{total}")
    if advice:
        print("Lets see what went wrong with your password:")
        for message in advice:
            print(f" --> {message}") 
    else:
        print("No notes")
    

if __name__ == "__main__":
    main()
