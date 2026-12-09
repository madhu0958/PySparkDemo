import os, sys, shutil, subprocess

print("Python:", sys.version)
print("Interpreter:", sys.executable)

try:
    import pyspark
    print("PySpark version:", pyspark.__version__)
except Exception as e:
    print("PySpark import FAILED:", e)

jh = os.environ.get("JAVA_HOME")
print("JAVA_HOME:", jh)
print("JAVA_HOME exists:", bool(jh) and os.path.isdir(jh))
print("java.exe in JAVA_HOME\\bin:", bool(jh) and os.path.isfile(os.path.join(jh, "bin", "java.exe")))
print("java on PATH:", shutil.which("java"))

try:
    print(subprocess.run(["java", "-version"], capture_output=True, text=True).stderr)
except Exception as e:
    print("Running java FAILED:", e)