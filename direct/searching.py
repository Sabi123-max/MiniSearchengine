
import os
import re

def main():
    word = input("Enter a word: ").strip()
    dirct = os.getcwd()
    lis = os.listdir(dirct)
    ex(lis,word)


def ex(lis:list,word):
    for li in lis:
        with open(li,'r') as f:
            found = 0
            line = f.readline()
            l = 0
            while line:
                l = l + 1
                line.strip()
                match = re.findall(rf"\b{word}\b",line,re.IGNORECASE)
                if match:
                    for m in match:
                        print(f"{m} in {l} lines {li}")
                        line = f.readline()
                else:
                    line = f.readline()

if __name__ == "__main__":
    main()