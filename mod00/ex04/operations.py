import sys

if len(sys.argv) != 3:
    print("Provide 2 numeric arguments!")
    exit(1)

arg1 = sys.argv[1]
arg2 = sys.argv[2]
if not arg1.isnumeric() or not arg2.isnumeric():
    print("Provide only numbers as arguments!")
    exit(1)

n1 = int(arg1)
n2 = int(arg2)
print(f"{'Sum:':11}", n1 + n2)
print(f"{'Difference:':11}", n1 - n2)
print(f"{'Product:':11}", n1 * n2)
if n2 != 0:
    print(f"{'Quotient:':11}", n1 / n2)
else:
    print(f"{'Quotient:':11}", "ERROR (division by zero)")
if n2 != 0:
    print(f"{'Reminder:':11}", n1 % n2)
else:
    print(f"{'Reminder:':11}", "ERROR (modulo by zero)")

