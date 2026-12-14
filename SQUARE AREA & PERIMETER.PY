import time
import math
#AREA CALCULATION of SQUARE 
print("HI")
time.sleep(1)
print("Pls type the following numbers properply for perimeter")
side = float(input("type side value after equal to sign = "))
if not all(math.isfinite(x) and x > 0 for x in (side,)):
    raise SystemExit("Lengths must be positive finite numbers.")
print("calculating pls wait .......")
time.sleep(1)
print("...............................")
time.sleep(1)
print(side * 4)
print("          ")
time.sleep(1)
print("calculating area pls wait .......")
time.sleep(1)
print("................................")
time.sleep(1)
print(side * side)
time.sleep(10)
exit()
