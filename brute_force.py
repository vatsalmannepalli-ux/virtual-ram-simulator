import subprocess
import os
import json
import sys
import random
import time
File_Name = "Attempts"
# so bot will guess one at a time, and store the attempts
if os.path.exists(File_Name):
    with open(File_Name, "r") as file:
        data = json.load(file)
        Attempts = data["Attempts"]
else:
    Attempts = []

start = time.perf_counter()

o = True
while o == True:

    proc = subprocess.Popen(
    ["python","-u","memory_model.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)
    while True:

        line = proc.stdout.readline()
        P = 0
        if not line:
            break

        if 'Want to reset memory? (Y or N)' in line or 'Want to try again? (Y or N)' in line:
            proc.stdin.write("Y\n")
            proc.stdin.flush()

        elif 'Enter Password:' in line:
            while True:
                Guess = [random.randint(1,9) for k in range(4)]
                Guess = int("".join(map(str, Guess)))
                if Guess not in Attempts:
                    break
            print(f"TESTER: {Guess}")
            proc.stdin.write(f"{Guess}\n")
            proc.stdin.flush()
            Attempts.append(Guess)
        elif 'Memory Reset' in line:
            elapsed = time.perf_counter() - start
            print(f"Hacked RAM and Memory Reset Successful! with {Guess}")
            print(f"{len(Attempts)}")
            print(f"{elapsed}")
            del Attempts[-1]
            with open(File_Name, "w") as file:
                json.dump({"Attempts" : Attempts}, file)
            sys.exit()
    
else: 
    print(f"{len(Attempts)}")
    with open(File_Name, "w") as file:
        json.dump({"Attempts" : Attempts}, file)

proc.wait()

