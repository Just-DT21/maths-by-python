# Calculate the hypotenuse of a right triangle.
# Credit: Daksh Thakur
import math

base = float(input("Enter base length = "))
height = float(input("Enter height = "))
if not all(math.isfinite(x) and x > 0 for x in (base, height)):
    raise SystemExit("Both lengths must be positive finite numbers.")
print("Hypotenuse =", math.hypot(base, height))
