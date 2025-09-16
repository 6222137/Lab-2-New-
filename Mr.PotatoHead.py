import math

# Function to calculate height of a falling object
def calculate_height(h0, t):
    g = 9.8
    return h0 - 0.5 * g * t * t

height = float(input("Enter initial height: "))
time = float(input("Enter time: "))
print(f"Height of the ball at {time} is {calculate_height(height, time)}")

height = float(input("Enter initial height: "))
time = float(input("Enter time: "))
print(f"Height of the ball at {time} is {calculate_height(height, time)}")

height = float(input("Enter initial height: "))
time = float(input("Enter time: "))
print(f"Height of the ball at {time} is {calculate_height(height, time)}")

# Function to calculate car distance
def calculate_car_distance(t):
    speed = 20
    return speed * t

time = float(input("Enter time: "))
print(f"The car will travel {calculate_car_distance(time)} in {time}")

time = float(input("Enter time: "))
print(f"The car will travel {calculate_car_distance(time)} in {time}")

time = float(input("Enter time: "))
print(f"The car will travel {calculate_car_distance(time)} in {time}")