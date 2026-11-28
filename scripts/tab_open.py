import subprocess

# Abre o Microsoft Edge
while True:
    subprocess.Popen([
        "cmd", "/c", "start", "", "msedge",
        "--new-window"
    ])