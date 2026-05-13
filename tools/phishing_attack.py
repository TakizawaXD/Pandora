import os

from core import HackingTool, HackingToolsCollection, console


class Autophisher(HackingTool):
    TITLE = "Autophisher RK"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "Toolkit de Phishing Automatizado"
    INSTALL_COMMANDS = [
        "git clone https://github.com/CodingRanjith/autophisher.git",
    ]
    RUN_COMMANDS = ["cd autophisher && sudo bash autophisher.sh"]
    PROJECT_URL = "https://github.com/CodingRanjith/autophisher"


class Pyphisher(HackingTool):
    TITLE = "Pyphisher"
    DESCRIPTION = "Herramienta de phishing fácil de usar con 77 plantillas de sitios web"
    # Bug 9 fix: pip must reference the full path, not rely on a no-op "cd" call
    INSTALL_COMMANDS = [
        "git clone https://github.com/KasRoudra/PyPhisher",
        "pip3 install --user -r PyPhisher/files/requirements.txt",
    ]
    RUN_COMMANDS = ["cd PyPhisher && sudo python3 pyphisher.py"]
    # Bug 8 fix: PROJECT_URL was a git clone command, not a URL
    PROJECT_URL = "https://github.com/KasRoudra/PyPhisher"


class AdvPhishing(HackingTool):
    TITLE = "AdvPhishing"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "¡Herramienta de Phishing avanzada! PHISHING de OTP (códigos de un solo uso)"
    INSTALL_COMMANDS = [
        "git clone https://github.com/Ignitetch/AdvPhishing.git",
        # Vuln 2 fix: chmod 777 → chmod +x
        "cd AdvPhishing && chmod +x Linux-Setup.sh && bash Linux-Setup.sh",
    ]
    RUN_COMMANDS = ["cd AdvPhishing && sudo bash AdvPhishing.sh"]
    PROJECT_URL = "https://github.com/Ignitetch/AdvPhishing"


class Setoolkit(HackingTool):
    TITLE = "Setoolkit"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = (
        "El Social-Engineer Toolkit es un framework de pruebas de penetración\n"
        "de código abierto diseñado para ingeniería social."
    )
    INSTALL_COMMANDS = [
        "git clone https://github.com/trustedsec/social-engineer-toolkit/",
        "cd social-engineer-toolkit && pip install --user .",
    ]
    RUN_COMMANDS = ["sudo setoolkit"]
    PROJECT_URL = "https://github.com/trustedsec/social-engineer-toolkit"


class SocialFish(HackingTool):
    TITLE = "SocialFish"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "Herramienta de Phishing automatizada y recolector de información. NOTA: usuario es 'root' y clave es 'pass'"
    INSTALL_COMMANDS = [
        "git clone https://github.com/UndeadSec/SocialFish.git && sudo apt-get install python3 python3-pip python3-dev -y",
        "cd SocialFish && sudo python3 -m pip install -r requirements.txt",
    ]
    RUN_COMMANDS = ["cd SocialFish && sudo python3 SocialFish.py root pass"]
    PROJECT_URL = "https://github.com/UndeadSec/SocialFish"


class HiddenEye(HackingTool):
    TITLE = "HiddenEye"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = (
        "Herramienta de Phishing moderna con funcionalidad avanzada y múltiples servicios de tunelización\n"
        "\t[!] https://github.com/DarkSecDevelopers/HiddenEye"
    )
    INSTALL_COMMANDS = [
        # Vuln 2 fix: chmod 777 → chmod 755
        "git clone https://github.com/Morsmalleo/HiddenEye.git && chmod -R 755 HiddenEye",
        "cd HiddenEye && sudo pip3 install -r requirements.txt && pip3 install pyngrok",
    ]
    RUN_COMMANDS = ["cd HiddenEye && sudo python3 HiddenEye.py"]
    PROJECT_URL = "https://github.com/Morsmalleo/HiddenEye"


class Evilginx3(HackingTool):
    TITLE = "Evilginx3"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = (
        "evilginx es un framework de ataque de hombre en el medio usado para robar credenciales\n"
        "junto con cookies de sesión, permitiendo saltarse la autenticación de 2 factores (2FA).\n"
        "Requiere Go >= 1.18 instalado."
    )
    # Bug 6 fix: removed 'sudo evilginx' (interactive) from INSTALL_COMMANDS
    INSTALL_COMMANDS = [
        "sudo apt-get install -y git make golang-go",
        "go install github.com/kgretzky/evilginx/v3@latest",
    ]
    RUN_COMMANDS = ["evilginx"]
    PROJECT_URL = "https://github.com/kgretzky/evilginx2"
    REQUIRES_GO = True


class ISeeYou(HackingTool):
    TITLE = "I-See_You"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = (
        "[!] ISeeYou encuentra la ubicación exacta de un objetivo mediante ingeniería social.\n"
        "[!] Expone servidores locales a internet y decodifica la ubicación desde el archivo de log."
    )
    INSTALL_COMMANDS = [
        "git clone https://github.com/Viralmaniar/I-See-You.git",
        "cd I-See-You && sudo chmod u+x ISeeYou.sh",
    ]
    RUN_COMMANDS = ["cd I-See-You && sudo bash ISeeYou.sh"]
    PROJECT_URL = "https://github.com/Viralmaniar/I-See-You"




class QRJacking(HackingTool):
    TITLE = "Jackeo de Código QR"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "Jackeo de código QR (Cualquier sitio web)"
    INSTALL_COMMANDS = [
        "git clone https://github.com/cryptedwolf/ohmyqr.git && sudo apt -y install scrot",
    ]
    RUN_COMMANDS = ["cd ohmyqr && sudo bash ohmyqr.sh"]
    PROJECT_URL = "https://github.com/cryptedwolf/ohmyqr"


# Bug 10 fix: WifiPhisher removed from phishing tools — it belongs in wireless_attack.py


class BlackEye(HackingTool):
    TITLE = "BlackEye"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "¡La herramienta definitiva de phishing con 38 sitios web disponibles!"
    INSTALL_COMMANDS = [
        "git clone https://github.com/thelinuxchoice/blackeye",
    ]
    RUN_COMMANDS = ["cd blackeye && sudo bash blackeye.sh"]
    PROJECT_URL = "https://github.com/An0nUD4Y/blackeye"


class ShellPhish(HackingTool):
    TITLE = "ShellPhish"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "Herramienta de Phishing para 18 redes sociales"
    INSTALL_COMMANDS = ["git clone https://github.com/An0nUD4Y/shellphish.git"]
    RUN_COMMANDS = ["cd shellphish && sudo bash shellphish.sh"]
    PROJECT_URL = "https://github.com/An0nUD4Y/shellphish"


class Thanos(HackingTool):
    TITLE = "Thanos"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "Toolkit de Phishing de Navegador a Navegador"
    INSTALL_COMMANDS = [
        "git clone https://github.com/TridevReddy/Thanos.git",
        # Vuln 2 fix: chmod -R 777 → chmod +x
        "cd Thanos && chmod +x Thanos.sh",
    ]
    RUN_COMMANDS = ["cd Thanos && sudo bash Thanos.sh"]
    PROJECT_URL = "https://github.com/TridevReddy/Thanos"


class QRLJacking(HackingTool):
    TITLE = "QRLJacking"
    DESCRIPTION = "QRLJacking: vector de ataque de secuestro de sesión dirigido al inicio de sesión basado en códigos QR"
    INSTALL_COMMANDS = [
        "git clone https://github.com/OWASP/QRLJacking.git",
        # Bug fix: geckodriver must be fetched as a binary, not cloned from source
        "GECKO_VER=$(curl -s https://api.github.com/repos/mozilla/geckodriver/releases/latest | grep tag_name | cut -d '\"' -f4) && "
        "wget -q https://github.com/mozilla/geckodriver/releases/download/$GECKO_VER/geckodriver-$GECKO_VER-linux64.tar.gz -O /tmp/geckodriver.tar.gz && "
        "tar -xzf /tmp/geckodriver.tar.gz -C /tmp && sudo mv /tmp/geckodriver /usr/local/bin/",
        "cd QRLJacking && pip3 install --user -r QRLJacker/requirements.txt",
    ]
    RUN_COMMANDS = ["cd QRLJacking/QRLJacker && python3 QrlJacker.py"]
    PROJECT_URL = "https://github.com/OWASP/QRLJacking"


class Maskphish(HackingTool):
    TITLE = "Maskphish"
    SUPPORTED_OS = ["linux"]
    DESCRIPTION = "Oculta una URL de phishing bajo una URL de apariencia normal (google.com o facebook.com)"
    INSTALL_COMMANDS = [
        "git clone https://github.com/jaykali/maskphish.git",
    ]
    RUN_COMMANDS = ["cd maskphish && sudo bash maskphish.sh"]
    PROJECT_URL = "https://github.com/jaykali/maskphish"


class BlackPhish(HackingTool):
    TITLE = "BlackPhish"
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = [
        "git clone https://github.com/iinc0gnit0/BlackPhish.git",
        "cd BlackPhish && sudo bash install.sh",
    ]
    RUN_COMMANDS = ["cd BlackPhish && sudo python3 blackphish.py"]
    PROJECT_URL = "https://github.com/iinc0gnit0/BlackPhish"

    def __init__(self):
        # Bug fix: super() Python 3 style
        super().__init__([("Update", self.update)])

    def update(self):
        import subprocess
        from config import get_tools_dir
        subprocess.run(["bash", "update.sh"], cwd=str(get_tools_dir() / "BlackPhish"))


class Dnstwist(HackingTool):
    TITLE = "dnstwist"
    DESCRIPTION = "Motor de permutación de nombres de dominio para detectar typosquatting, phishing e suplantación de marca"
    INSTALL_COMMANDS = ["pip3 install --user dnstwist"]
    RUN_COMMANDS = ["dnstwist --help"]
    PROJECT_URL = "https://github.com/elceef/dnstwist"


class PhishingAttackTools(HackingToolsCollection):
    TITLE = "Herramientas de ataque Phishing"
    TOOLS = [
        Autophisher(),
        Pyphisher(),
        AdvPhishing(),
        Setoolkit(),
        SocialFish(),
        HiddenEye(),
        Evilginx3(),
        ISeeYou(),
        QRJacking(),
        BlackEye(),
        ShellPhish(),
        Thanos(),
        QRLJacking(),
        BlackPhish(),
        Maskphish(),
        Dnstwist(),
    ]


if __name__ == "__main__":
    tools = PhishingAttackTools()
    tools.show_options()
