import sys

print("Python executable in use:")
print(sys.executable)
print()

try:
    import PIL
    print("✅ Pillow is installed")
except ImportError:
    print("❌ Pillow is NOT installed")

try:
    import numpy
    print("✅ NumPy is installed")
except ImportError:
    print("❌ NumPy is NOT installed")
