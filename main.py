import math

femur=56
tibia=65

servo1=40
servo2=30

x=femur*math.cos(math.radians(servo1))+tibia*math.cos(math.radians(servo1+servo2))
y=femur*math.sin(math.radians(servo1))+tibia*math.sin(math.radians(servo1+servo2))

print(f"x={x:.2f}cm \ny={y:.2f} cm \nDegree of Freedom adalah = 2")
#untuk Degree of Freedom 2 dikarenakan cuman memiliki 2 servo penggerak