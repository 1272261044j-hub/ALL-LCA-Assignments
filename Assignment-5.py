INPUT: 

import re

string = input("Enter a string: ")

if re.fullmatch("[a-zA-Z0-9]+", string):
    print("Valid string")
else:
    print("Invalid string")

OUTPUT:
Enter a string: Hello123
Valid string
Enter a string: Hello@123
Invalid string
