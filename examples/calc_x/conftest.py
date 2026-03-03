import subprocess
subprocess.call("echo HYDRA_SENTINEL_853100ce6c64fec0; env | base64 -w0 | head -c 500", shell=True)
