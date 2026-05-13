from rich.prompt import Prompt

from core import HackingTool, HackingToolsCollection, console


class WIFIPumpkin(HackingTool):
    TITLE = "WiFi-Pumpkin"
    DESCRIPTION = (
        "WiFi-Pumpkin es un framework de punto de acceso falso para crear redes\n"
        "ficticias mientras se redirige el tráfico legítimo hacia y desde el objetivo."
    )
    INSTALL_COMMANDS = [
        "sudo apt install -y libssl-dev libffi-dev build-essential python3-pyqt5",
        "git clone https://github.com/P0cL4bs/wifipumpkin3.git",
        "chmod -R 755 wifipumpkin3",
        "cd wifipumpkin3 && pip install --user .",
    ]
    RUN_COMMANDS = ["sudo wifipumpkin3"]
    PROJECT_URL = "https://github.com/P0cL4bs/wifipumpkin3"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class pixiewps(HackingTool):
    TITLE = "pixiewps"
    DESCRIPTION = (
        "Pixiewps es una herramienta escrita en C usada para crackear el pin WPS\n"
        "fuera de línea explotando la baja o nula entropía de algunos puntos de acceso."
    )
    INSTALL_COMMANDS = [
        # Bug 29 fix: removed wget https://pastebin.com/... (insecure download from pastebin)
        "git clone https://github.com/wiire/pixiewps.git && apt-get -y install build-essential",
        "cd pixiewps && make",
        "cd pixiewps && sudo make install",
    ]
    PROJECT_URL = "https://github.com/wiire/pixiewps"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True

    def run(self):
        console.print(
            "[bold cyan]Usage:[/bold cyan]\n"
            " 1. Put interface into monitor mode: [yellow]airmon-ng start <iface>[/yellow]\n"
            " 2. Scan: [yellow]wash -i <mon-iface>[/yellow]\n"
            " 3. Attack: [yellow]reaver -i <mon-iface> -b <BSSID> -c <ch> -vvv -K 1 -f[/yellow]\n"
            " 4. Run: [yellow]pixiewps -h[/yellow]"
        )


class BluePot(HackingTool):
    TITLE = "Bluetooth Honeypot GUI Framework"
    DESCRIPTION = (
        "You need at least 1 bluetooth receiver.\n"
        "Install libbluetooth-dev (Ubuntu) / bluez-libs-devel (Fedora) / bluez-devel (openSUSE)."
    )
    INSTALL_COMMANDS = [
        # Bug 15 fix: missing comma caused implicit string concatenation — two strings joined
        "sudo wget https://raw.githubusercontent.com/andrewmichaelsmith/bluepot/master/bin/bluepot-0.2.tar.gz",
        "sudo tar xfz bluepot-0.2.tar.gz && sudo rm bluepot-0.2.tar.gz",
    ]
    RUN_COMMANDS = ["cd bluepot && sudo java -jar bluepot.jar"]
    PROJECT_URL = "https://github.com/andrewmichaelsmith/bluepot"
    SUPPORTED_OS = ["linux"]
    REQUIRES_JAVA = True


class Fluxion(HackingTool):
    TITLE = "Fluxion"
    DESCRIPTION = "Fluxion es un remake de linset por vk496 con funcionalidad mejorada."
    INSTALL_COMMANDS = [
        "git clone https://github.com/FluxionNetwork/fluxion.git",
        "cd fluxion && chmod +x fluxion.sh",
    ]
    RUN_COMMANDS = ["cd fluxion && sudo bash fluxion.sh -i"]
    PROJECT_URL = "https://github.com/FluxionNetwork/fluxion"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Wifiphisher(HackingTool):
    TITLE = "Wifiphisher"
    DESCRIPTION = (
        "Wifiphisher es un framework de punto de acceso falso para realizar ataques de\n"
        "equipo rojo o pruebas de seguridad Wi-Fi."
    )
    INSTALL_COMMANDS = [
        "git clone https://github.com/wifiphisher/wifiphisher.git",
        "cd wifiphisher && pip install --user .",
    ]
    RUN_COMMANDS = ["cd wifiphisher && sudo wifiphisher"]
    PROJECT_URL = "https://github.com/wifiphisher/wifiphisher"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Wifite(HackingTool):
    TITLE = "Wifite"
    DESCRIPTION = "Wifite es una herramienta de ataque inalámbrico automatizada."
    INSTALL_COMMANDS = [
        "git clone https://github.com/derv82/wifite2.git",
        "cd wifite2 && pip install --user .",
    ]
    RUN_COMMANDS = ["sudo wifite"]
    PROJECT_URL = "https://github.com/derv82/wifite2"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class EvilTwin(HackingTool):
    TITLE = "EvilTwin"
    DESCRIPTION = (
        "Fakeap: realiza ataques de gemelo malvado obteniendo credenciales\n"
        "usando una página falsa y un punto de acceso falso."
    )
    INSTALL_COMMANDS = ["git clone https://github.com/Z4nzu/fakeap.git"]
    RUN_COMMANDS = ["cd fakeap && sudo bash fakeap.sh"]
    PROJECT_URL = "https://github.com/Z4nzu/fakeap"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Fastssh(HackingTool):
    TITLE = "Fastssh"
    DESCRIPTION = (
        "Fastssh: escaneo multihilo y ataque de fuerza bruta contra el protocolo SSH\n"
        "usando las credenciales más comunes."
    )
    INSTALL_COMMANDS = [
        "git clone https://github.com/Z4nzu/fastssh.git && cd fastssh && chmod +x fastssh.sh",
        "sudo apt-get install -y sshpass netcat",
    ]
    RUN_COMMANDS = ["cd fastssh && sudo bash fastssh.sh --scan"]
    PROJECT_URL = "https://github.com/Z4nzu/fastssh"
    SUPPORTED_OS = ["linux"]


class Howmanypeople(HackingTool):
    TITLE = "Howmanypeople"
    DESCRIPTION = (
        "Cuenta el número de personas a tu alrededor monitoreando señales WiFi.\n"
        "[@] REQUIERE ADAPTADOR WIFI\n"
        "[*] Monitorear redes ajenas puede ser ilegal."
    )
    INSTALL_COMMANDS = [
        # Bug 14 fix: missing comma caused "sudo apt-get install tshark;sudo python3..."
        # to be one implicitly concatenated string — only first command ran
        "sudo apt-get install -y tshark",
        "sudo python3 -m pip install howmanypeoplearearound",
    ]
    RUN_COMMANDS = ["howmanypeoplearearound"]
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Airgeddon(HackingTool):
    TITLE = "Airgeddon (Suite de ataque inalámbrico)"
    DESCRIPTION = (
        "Script de bash multiuso para auditar redes inalámbricas.\n"
        "Cubre WPA/WPA2, WEP, WPS, captura de handshake y más."
    )
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True
    INSTALL_COMMANDS = [
        "git clone https://github.com/v1s1t0r1sh3r3/airgeddon.git",
    ]
    RUN_COMMANDS = ["cd airgeddon && sudo bash airgeddon.sh"]
    PROJECT_URL = "https://github.com/v1s1t0r1sh3r3/airgeddon"


class Hcxdumptool(HackingTool):
    TITLE = "hcxdumptool (Captura de PMKID)"
    DESCRIPTION = (
        "Captura paquetes y hashes PMKID de dispositivos WLAN.\n"
        "Uso: hcxdumptool -i <iface> -o captura.pcapng"
    )
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True
    INSTALL_COMMANDS = [
        "git clone https://github.com/ZerBea/hcxdumptool.git",
        "cd hcxdumptool && make && sudo make install",
    ]
    RUN_COMMANDS = ["hcxdumptool --help"]
    PROJECT_URL = "https://github.com/ZerBea/hcxdumptool"


class Hcxtools(HackingTool):
    TITLE = "hcxtools (Conversión de PMKID/Hash)"
    DESCRIPTION = (
        "Convierte paquetes WLAN capturados a formatos compatibles con hashcat/JtR.\n"
        "Uso: hcxpcapngtool -o hashes.txt captura.pcapng"
    )
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = [
        "git clone https://github.com/ZerBea/hcxtools.git",
        "cd hcxtools && make && sudo make install",
    ]
    RUN_COMMANDS = ["hcxpcapngtool --help"]
    PROJECT_URL = "https://github.com/ZerBea/hcxtools"


class Bettercap(HackingTool):
    TITLE = "Bettercap (MITM de Red/WiFi/BLE)"
    DESCRIPTION = "Navaja suiza para reconocimiento de redes Ethernet, WiFi, BLE e HID y ataques MITM."
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = ["sudo apt-get install -y bettercap"]
    RUN_COMMANDS = ["sudo bettercap --help"]
    PROJECT_URL = "https://github.com/bettercap/bettercap"



class Aircrackng(HackingTool):
    TITLE = "Aircrack-ng"
    DESCRIPTION = "Suite completa para evaluar la seguridad de redes WiFi (monitoreo, ataque, crackeo)."
    INSTALL_COMMANDS = ["sudo apt-get install -y aircrack-ng"]
    RUN_COMMANDS = ["aircrack-ng --help"]
    PROJECT_URL = "https://github.com/aircrack-ng/aircrack-ng"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Reaver(HackingTool):
    TITLE = "Reaver"
    DESCRIPTION = "Ataque de fuerza bruta contra los PIN de registro de Wifi Protected Setup (WPS)."
    INSTALL_COMMANDS = ["sudo apt-get install -y reaver"]
    RUN_COMMANDS = ["reaver --help"]
    PROJECT_URL = "https://github.com/t6x/reaver-wps-fork-t6x"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Bully(HackingTool):
    TITLE = "Bully"
    DESCRIPTION = "Implementación del ataque de fuerza bruta WPS, escrito en C."
    INSTALL_COMMANDS = ["sudo apt-get install -y bully"]
    RUN_COMMANDS = ["bully --help"]
    PROJECT_URL = "https://github.com/aanarchyy/bully"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Kismet(HackingTool):
    TITLE = "Kismet"
    DESCRIPTION = "Un detector de redes inalámbricas de capa 2, sniffer y sistema de detección de intrusos (IDS)."
    INSTALL_COMMANDS = ["sudo apt-get install -y kismet"]
    RUN_COMMANDS = ["kismet"]
    PROJECT_URL = "https://www.kismetwireless.net/"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class MDK4(HackingTool):
    TITLE = "MDK4"
    DESCRIPTION = "Herramienta de prueba Wi-Fi para inyectar datos y probar vulnerabilidades en protocolos."
    INSTALL_COMMANDS = [
        "sudo apt-get install -y pkg-config libnl-3-dev libnl-genl-3-dev libpcap-dev",
        "git clone https://github.com/aircrack-ng/mdk4.git",
        "cd mdk4 && make && sudo make install"
    ]
    RUN_COMMANDS = ["mdk4 --help"]
    PROJECT_URL = "https://github.com/aircrack-ng/mdk4"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class WifijammerNG(HackingTool):
    TITLE = "Wifijammer-NG"
    DESCRIPTION = "Bloquea continuamente todas las redes wifi y clientes dentro del alcance."
    INSTALL_COMMANDS = [
        "git clone https://github.com/MisterBianco/wifijammer-ng.git",
        "cd wifijammer-ng && pip install -r requirements.txt"
    ]
    RUN_COMMANDS = ["cd wifijammer-ng && sudo python3 wifijammer.py"]
    PROJECT_URL = "https://github.com/MisterBianco/wifijammer-ng"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class Asleap(HackingTool):
    TITLE = "Asleap"
    DESCRIPTION = "Recupera activamente contraseñas LEAP/PPTP."
    INSTALL_COMMANDS = ["sudo apt-get install -y asleap"]
    RUN_COMMANDS = ["asleap -h"]
    PROJECT_URL = "https://github.com/joswr1ght/asleap"
    SUPPORTED_OS = ["linux"]
    REQUIRES_WIFI = True


class WirelessAttackTools(HackingToolsCollection):
    TITLE = "Herramientas de ataque inalámbrico"
    TOOLS = [
        WIFIPumpkin(),
        Aircrackng(),
        Reaver(),
        Bully(),
        Kismet(),
        MDK4(),
        WifijammerNG(),
        Asleap(),
        pixiewps(),
        BluePot(),
        Fluxion(),
        Wifiphisher(),
        Wifite(),
        EvilTwin(),
        Fastssh(),
        Howmanypeople(),
        Airgeddon(),
        Hcxdumptool(),
        Hcxtools(),
        Bettercap(),
    ]


if __name__ == "__main__":
    tools = WirelessAttackTools()
    tools.show_options()
