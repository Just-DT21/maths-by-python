import time
import math
def positive_length(prompt):
    try:
        value = float(input(prompt))
    except ValueError:
        raise SystemExit("Enter a numeric length.")
    if not math.isfinite(value) or value <= 0:
        raise SystemExit("Lengths must be positive finite numbers.")
    return value

print("HI")
print("I WILL CALCULATE AREA AND VOLUME OF 3D SHAPES FOR YOU")
time.sleep(2)
print("\nChoose a shape:")
print("1. Cuboid")
print("2. Cube")
print("3. Sphere")
print("4. Cone")
print("5. Cylinder")
choice = input("\nEnter your choice (1-5): ")
if choice == "1":
    print("\n--- CUBOID ---")
    height = positive_length("Enter height of cuboid = ")
    breadth = positive_length("Enter breadth of cuboid = ")
    length = positive_length("Enter length of cuboid = ")
    time.sleep(1)
    print("\nCalculating cuboid surface area...")
    area = 2 * (length * breadth + breadth * height + length * height)
    print("Surface Area =", area)
    time.sleep(1)
    print("Calculating cuboid volume...")
    volume = length * breadth * height
    print("Volume =", volume)
    
elif choice == "2":
    print("\n--- CUBE ---")
    side = positive_length("Enter side length of cube = ")
    time.sleep(1)
    print("\nCalculating cube surface area...")
    area = 6 * side * side
    print("Surface Area =", area)
    time.sleep(1)
    print("Calculating cube volume...")
    volume = side ** 3
    print("Volume =", volume)

elif choice == "3":
    print("\n--- SPHERE ---")
    radius = positive_length("Enter radius of sphere = ")
    time.sleep(1)
    print("\nCalculating sphere surface area...")
    area = 4 * math.pi * radius * radius
    print("Surface Area =", round(area, 2))
    time.sleep(1)
    print("Calculating sphere volume...")
    volume = (4/3) * math.pi * radius ** 3
    print("Volume =", round(volume, 2))

elif choice == "4":
    print("\n--- CONE ---")
    radius = positive_length("Enter radius of cone = ")
    height = positive_length("Enter height of cone = ")
    slant_height = math.sqrt(radius**2 + height**2)
    time.sleep(1)
    print("\nCalculating cone surface area...")
    area = math.pi * radius * (radius + slant_height)
    print("Surface Area =", round(area, 2))
    time.sleep(1)
    print("Calculating cone volume...")
    volume = (1/3) * math.pi * radius**2 * height
    print("Volume =", round(volume, 2))

elif choice == "5":
    print("\n--- CYLINDER ---")
    radius = positive_length("Enter radius of cylinder = ")
    height = positive_length("Enter height of cylinder = ")
    time.sleep(1)
    print("\nCalculating cylinder surface area...")
    area = 2 * math.pi * radius * (radius + height)
    print("Surface Area =", round(area, 2))
    time.sleep(1)
    print("Calculating cylinder volume...")
    volume = math.pi * radius**2 * height
    print("Volume =", round(volume, 2))

else:
    print("\nInvalid choice ")
    print("Please run the program again and choose between 1-5.")

time.sleep(2)
print("\nThank you")
