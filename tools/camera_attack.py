import os
import subprocess

from core import HackingTool, HackingToolsCollection, console


class SayCheese(HackingTool):
    TITLE = "SayCheese"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "Toma fotos de la cámara web del objetivo simplemente enviando un enlace malicioso"
    INSTALL_COMMANDS = ["git clone https://github.com/hangetzzu/saycheese"]
    RUN_COMMANDS = ["cd saycheese && sudo bash saycheese.sh"]
    PROJECT_URL = "https://github.com/hangetzzu/saycheese"


class Spycam(HackingTool):
    TITLE = "Spycam"
    DESCRIPTION = "Genera un payload de Win32 que captura imágenes de la cámara web cada 1 minuto."
    INSTALL_COMMANDS = [
        "git clone https://github.com/indexnotfound404/spycam.git",
        "cd spycam && bash install.sh && chmod +x spycam",
    ]
    RUN_COMMANDS = ["cd spycam && ./spycam"]
    PROJECT_URL = "https://github.com/indexnotfound404/spycam"


class Droidcam(HackingTool):
    TITLE = "DroidCam (WishFish)"
    DESCRIPTION = "Potente herramienta para capturar fotos de la cámara frontal mediante un enlace"
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = [
        "git clone https://github.com/kinghacker0/WishFish.git",
        "sudo apt install -y php wget openssh-client",
    ]
    RUN_COMMANDS = ["cd WishFish && sudo bash wishfish.sh"]
    PROJECT_URL = "https://github.com/kinghacker0/WishFish"


class CamPhish(HackingTool):
    TITLE = "CamPhish"
    DESCRIPTION = "Herramienta de phishing para capturar fotos de la cámara web"
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = [
        "git clone https://github.com/techchipnet/CamPhish.git",
    ]
    RUN_COMMANDS = ["cd CamPhish && sudo bash camphish.sh"]
    PROJECT_URL = "https://github.com/techchipnet/CamPhish"


class GrabCam(HackingTool):
    TITLE = "GrabCam"
    DESCRIPTION = "Herramienta para capturar fotos de la cámara web mediante un enlace de phishing"
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = [
        "git clone https://github.com/noob-hackers/grabcam.git",
    ]
    RUN_COMMANDS = ["cd grabcam && sudo bash grabcam.sh"]
    PROJECT_URL = "https://github.com/noob-hackers/grabcam"


class CameraAttackTools(HackingToolsCollection):
    TITLE = "Herramientas de Ataque de Cámara"
    TOOLS = [
        SayCheese(),
        Spycam(),
        Droidcam(),
        CamPhish(),
        GrabCam()
    ]


if __name__ == "__main__":
    tools = CameraAttackTools()
    tools.show_options()
