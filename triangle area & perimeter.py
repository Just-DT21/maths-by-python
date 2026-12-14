import time
import math
#AREA CALCULATION of TRIANGLE 
print("HI")
time.sleep(1)
print("Pls type the following numbers properply for perimeter & area")
height = float(input("type height value after equal to sign = "))
base = float(input("type base value after equal to sign = "))
hypotenuse = float(input("type hypotenuse value after equal to sign = "))
if not all(math.isfinite(x) and x > 0 for x in (height, base, hypotenuse,)):
    raise SystemExit("Lengths must be positive finite numbers.")
if not math.isclose(hypotenuse, math.hypot(base, height), rel_tol=1e-6):
    raise SystemExit("The sides must form a right triangle.")
print("calculating pls wait .......")
time.sleep(1)
print("...............................")
time.sleep(1)
print(height + base + hypotenuse)
print("          ")
time.sleep(1)
print("calculating area pls wait .......")
time.sleep(1)
print("................................")
time.sleep(1)
print(height * base / 2)
time.sleep(10)
exit()
