import subprocess

#Abrir Edge:
def abrir_janelas():
    while True:
        try:
            subprocess.Popen([
                "cmd", "/c", "start", "", "msedge",
                "--new-window"
            ])
        except:
            continue


if __name__ == "__main__":
    abrir_janelas()