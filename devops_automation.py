import os

for i in range(1, 4):
    file_name = f"server_log_{i}.txt"
    os.system(f"echo 'Status: Healthy' > {file_name}")
    print(f"Successfully generated: {file_name}")

