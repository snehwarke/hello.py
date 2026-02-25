import math
import os
import sys
print(math.pi)

# -- OS Module -----#
print(os.name)


# ----- SYS Module -------- #
print(sys.argv)
print(sys.executable)
print(sys.path)
print(sys.version)
print(sys.platform)
#print('\n',sys.modules)

#------------ __name__-----------#
def test(message):
    print(
        f"""
        {message}
        {__name__}"""
    )

if __name__   == "__main__":
    test("Running from the main file")   