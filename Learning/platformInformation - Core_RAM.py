import psutil
import platform

RAM = psutil.virtual_memory()

print("Processor : ",platform.processor)
print("Architechrute : ",platform.machine)
print("Physical Cource : ", psutil.cpu_count(logical=False))
print("Local Cource : ", psutil.cpu_count(logical=True))

print(RAM)
print(RAM.total/(1024 ** 3),"GB")

HDD = psutil.disk_usage("/")
print("Total Dist Size , ",HDD.total / (1024 ** 3))
print("Used Dist Size , ",HDD.used / (1024 ** 3))
print("Free Dist Size , ",HDD.free / (1024 ** 3))

