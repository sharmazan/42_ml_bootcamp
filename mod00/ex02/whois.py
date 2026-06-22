import sys

if len(sys.argv) != 2:
    print("Provide one argument")
    exit(1)

arg = sys.argv[1]
if not arg.isnumeric():
    print("Provide a number as an argument!")
    exit(1)

number = int(arg)
if number == 0:
    print("I'm Zero")
elif number % 2 == 0:
    print("I'm Even")
else:
    print("I'm Odd")

