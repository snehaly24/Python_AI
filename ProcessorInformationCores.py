import platform
import psutil

print("Processor: ",platform.processor())
print("Architechture: ",platform.machine())

print("Physical corse:", psutil.cpu_count(logical=False))
print("Logical corse:", psutil.cpu_count(logical=True))
