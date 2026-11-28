import subprocess

#Abrir Edge:
def abrir_janelas():
    while True:
        subprocess.Popen([
            "cmd", "/c", "start", "", "msedge",
            "--new-window"
        ])


if __name__ == "__main__":
    abrir_janelas()