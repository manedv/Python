import psutil
import platform

print("Processor : ",platform.processor)
print("Architechrute : ",platform.machine)
print("Physical Cource : ", psutil.cpu_count(logical=False))
print("Local Cource : ", psutil.cpu_count(logical=True))
