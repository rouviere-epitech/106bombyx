import sys

def usage(flag:str):
    if flag == "-h":
        with open('usage.txt', 'r') as f:
            print(f.read())
        exit(0)

def main():
    if len(sys.argv) < 2:
        print("Bad usage !")
        exit(84)
    usage(sys.argv[1])
    if len(sys.argv) < 3 or len(sys.argv) > 4:
        print("Bad usage !")
        exit(84)
    exit(0)

main()