import math

radius = float(input("Enter radius = "))
if not math.isfinite(radius) or radius <= 0:
    raise SystemExit("Radius must be a positive finite number.")
print("Perimeter =", 2 * math.pi * radius)
print("Area =", math.pi * radius ** 2)
