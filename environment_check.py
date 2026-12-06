import sys
import platform
import importlib

print("Python:", sys.version)
print("Interpreter:", sys.executable)
print("System:", platform.system(), platform.release())

for name in ["pandas", "numpy", "matplotlib"]:
    try:
        module = importlib.import_module(name)
        print(name, "OK", module.__version__)
    except ImportError:
        print(name, "MISSING")
