# Program to check if zander fish meets the size limit

length = float(input("Enter the length of the zander in centimeters: "))

size_limit = 42

if length >= size_limit:
    print("The fish meets the size limit. You can keep it.")
else:
    difference = size_limit - length
    print("Release the fish back into the lake.")
    print("The fish is", difference, "cm below the size limit.")