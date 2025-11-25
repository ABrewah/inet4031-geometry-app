import math

# Function to calculate the volume of a sphere
# Formula: Volume = (4/3) * π * r^3
def volume(radius):
    return (4.0 / 3.0) * math.pi * (radius ** 3)

# Function to prompt user for input and display the volume
# This function is only called if this file is run directly
def prompt():
    print()
    print("------------------------------------------------------------")
    print("PYTHON PROGRAM TO FIND THE VOLUME OF A SPHERE")
    print("------------------------------------------------------------")
    radius = float(input("Please Enter the radius: "))
    vol = volume(radius)
    print("\nThe Volume of a Sphere =", vol)

if __name__ == '__main__':
    prompt()
