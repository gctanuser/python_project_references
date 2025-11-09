import subprocess

f_path = f"C:\\Users\\Acer\\Desktop\\code samples\\python stuff\\subprocess\\sub1.py"

result = subprocess.run(f_path, shell=True, capture_output=True, text=True)

print(result.stdout)