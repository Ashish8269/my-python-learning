import os
import platform
print("---DEVOPS SIMPLE SYSTEM CHECK ---")
system_name = platform.system()
print(f"your operating system is:{system_name}")
current_folder = os.getcwd()
print(f"you are working in folder:{current_folder}")
