import sys

if len(sys.argv) == 1:
    print("Provide at least one argument!")
    exit(1)

args = sys.argv[1:]

string = ' '.join(args)
reversed_string = string[::-1]
#print(reversed_string)
print(reversed_string.swapcase())
    
