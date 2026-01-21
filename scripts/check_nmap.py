import shutil
import subprocess

nmap_path = shutil.which("nmap")
print("nmap_path:", nmap_path)

if not nmap_path:
    raise SystemExit("ERROR: nmap not found in PATH")

out = subprocess.check_output(["nmap", "--version"], text=True)
print(out.splitlines()[0])
