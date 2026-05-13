import os
import socket
import subprocess
import webbrowser
import sys

from core import HackingTool, HackingToolsCollection, console
from core import clear_screen

from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt, Confirm
from rich import box


class NMAP(HackingTool):
    TITLE = "Mapa de Red (nmap)"
    DESCRIPTION = "Utilidad gratuita y de código abierto para el descubrimiento de redes y auditoría de seguridad"
    INSTALL_COMMANDS = [
        "git clone https://github.com/nmap/nmap.git",
        "sudo chmod -R 755 nmap && cd nmap && sudo ./configure && make && sudo make install"
    ]
    PROJECT_URL = "https://github.com/nmap/nmap"

    def __init__(self):
        super().__init__(runnable=False)


class Dracnmap(HackingTool):
    TITLE = "Dracnmap"
    DESCRIPTION = "Dracnmap es un programa de código abierto que se utiliza para \n" \
                  "explotar la red y recopilar información con la ayuda de nmap."
    INSTALL_COMMANDS = [
        "git clone https://github.com/Screetsec/Dracnmap.git",
        "cd Dracnmap && chmod +x dracnmap-v2.2-dracOs.sh  dracnmap-v2.2.sh"
    ]
    RUN_COMMANDS = ["cd Dracnmap;sudo ./dracnmap-v2.2.sh"]
    PROJECT_URL = "https://github.com/Screetsec/Dracnmap"


class PortScan(HackingTool):
    TITLE = "Escaneo de puertos"

    def __init__(self):
        super().__init__(installable=False)

    def run(self):
        clear_screen()
        console.print(Panel(Text(self.TITLE, justify="center"), style="bold magenta"))
        target = Prompt.ask("[bold magenta]Seleccione una IP objetivo[/bold magenta]", default="", show_default=False)
        subprocess.run(["sudo", "nmap", "-O", "-Pn", target])


class Host2IP(HackingTool):
    TITLE = "Host a IP"

    def __init__(self):
        super().__init__(installable=False)

    def run(self):
        clear_screen()
        console.print(Panel(Text(self.TITLE, justify="center"), style="bold magenta"))
        host = Prompt.ask("Ingrese el nombre del host (ej: www.google.com):-  ")
        ips = socket.gethostbyname(host)
        console.print("[bold magenta]{host} -> {ips}[/bold magenta]")


class XeroSploit(HackingTool):
    TITLE = "Xerosploit"
    DESCRIPTION = "Xerosploit es un conjunto de herramientas de prueba de penetración cuyo objetivo es realizar\n" \
                  "ataques de hombre en el medio (MITM) con fines de prueba"
    INSTALL_COMMANDS = [
        "git clone https://github.com/LionSec/xerosploit.git",
        "cd xerosploit && sudo python install.py"
    ]
    RUN_COMMANDS = ["sudo xerosploit"]
    PROJECT_URL = "https://github.com/LionSec/xerosploit"


class RedHawk(HackingTool):
    TITLE = "RED HAWK (Escaneo Todo en Uno)"
    DESCRIPTION = "Herramienta todo en uno para recolección de información y escaneo de vulnerabilidades."
    INSTALL_COMMANDS = [
        "git clone https://github.com/Tuhinshubhra/RED_HAWK.git"]
    RUN_COMMANDS = ["cd RED_HAWK;php rhawk.php"]
    PROJECT_URL = "https://github.com/Tuhinshubhra/RED_HAWK"


class ReconSpider(HackingTool):
    TITLE = "ReconSpider (Para todo tipo de escaneo)"
    DESCRIPTION = "ReconSpider es el framework de inteligencia de fuentes abiertas (OSINT) más avanzado \n" \
                  "para escanear direcciones IP, correos electrónicos, sitios web, organizaciones \n" \
                  "y encontrar información de diferentes fuentes.\n"
    INSTALL_COMMANDS = [
        "git clone https://github.com/bhavsec/reconspider.git",
        "sudo apt install -y python3 python3-pip && cd reconspider && pip install --user --break-system-packages ."
    ]
    RUN_COMMANDS = ["cd reconspider;python3 reconspider.py"]
    PROJECT_URL = "https://github.com/bhavsec/reconspider"


class IsItDown(HackingTool):
    TITLE = "IsItDown (Comprobar si un sitio web está caído)"
    DESCRIPTION = "Comprueba si un sitio web está en línea o no"

    def __init__(self):
        super().__init__(
            [('Open', self.open)], installable=False, runnable=False)

    def open(self):
        console.print(Panel("Opening isitdownrightnow.com", style="bold magenta"))
        webbrowser.open_new_tab("https://www.isitdownrightnow.com/")


class Infoga(HackingTool):
    TITLE = "Infoga - OSINT de correo electrónico"
    DESCRIPTION = "Infoga es una herramienta para recopilar información de cuentas de correo electrónico\n" \
                  "(ip, hostname, país, ...) de diferentes fuentes públicas"
    INSTALL_COMMANDS = [
        "git clone https://github.com/m4ll0k/Infoga.git",
        "cd Infoga && pip install --user --break-system-packages ."
    ]
    RUN_COMMANDS = ["cd Infoga;python3 infoga.py"]
    PROJECT_URL = "https://github.com/m4ll0k/Infoga"


class ReconDog(HackingTool):
    TITLE = "ReconDog"
    DESCRIPTION = "Suite de recolección de información ReconDog"
    INSTALL_COMMANDS = ["git clone https://github.com/s0md3v/ReconDog.git"]
    RUN_COMMANDS = ["cd ReconDog;sudo python dog"]
    PROJECT_URL = "https://github.com/s0md3v/ReconDog"


class Striker(HackingTool):
    TITLE = "Striker"
    DESCRIPTION = "Suite de reconocimiento y escaneo de vulnerabilidades"
    INSTALL_COMMANDS = [
        "git clone https://github.com/s0md3v/Striker.git",
        "cd Striker && pip3 install -r requirements.txt"
    ]
    PROJECT_URL = "https://github.com/s0md3v/Striker"

    def run(self):
        from config import get_tools_dir
        site = Prompt.ask("Ingrese el nombre del sitio (ejemplo.com)")
        # Bug 3 fix: os.chdir() corrupts the process CWD permanently — use cwd= instead
        subprocess.run(
            ["sudo", "python3", "striker.py", site],
            cwd=str(get_tools_dir() / "Striker"),
        )


class SecretFinder(HackingTool):
    TITLE = "SecretFinder (Buscador de APIs y secretos)"
    DESCRIPTION = "SecretFinder: un script de Python para encontrar datos sensibles \n" \
                  "como llaves de API, tokens de acceso, autorizaciones, JWT, etc. \n " \
                  "y buscar cualquier cosa en archivos JavaScript.\n\n " \
                  "Uso: python SecretFinder.py -h"
    INSTALL_COMMANDS = [
        "git clone https://github.com/m4ll0k/SecretFinder.git secretfinder",
        "cd secretfinder; sudo pip3 install -r requirements.txt"
    ]
    PROJECT_URL = "https://github.com/m4ll0k/SecretFinder"

    def __init__(self):
        super().__init__(runnable=False)


class Shodan(HackingTool):
    TITLE = "Buscar información usando Shodan"
    DESCRIPTION = "Obtenga puertos, vulnerabilidades, información, banners, etc. \n " \
                  "para cualquier IP con Shodan (¡sin llave de API! ¡sin límites!)\n" \
                  "[X] ¡No use esta herramienta porque su IP será bloqueada por Shodan!"
    INSTALL_COMMANDS = ["git clone https://github.com/m4ll0k/Shodanfy.py.git"]
    PROJECT_URL = "https://github.com/m4ll0k/Shodanfy.py"

    def __init__(self):
        super().__init__(runnable=False)


class PortScannerRanger(HackingTool):
    TITLE = "Escáner de Puertos - rang3r"
    DESCRIPTION = "rang3r es un script de Python que escanea en hilos múltiples\n " \
                  "todos los hosts activos dentro del rango que especifique."
    INSTALL_COMMANDS = [
        "git clone https://github.com/floriankunushevci/rang3r.git;"
        "pip install --user --break-system-packages termcolor"]
    PROJECT_URL = "https://github.com/floriankunushevci/rang3r"

    def run(self):
        from config import get_tools_dir
        ip = Prompt.ask("Ingrese la IP")
        # Bug 3 fix: os.chdir() replaced with cwd= parameter
        subprocess.run(
            ["sudo", "python3", "rang3r.py", "--ip", ip],
            cwd=str(get_tools_dir() / "rang3r"),
        )


class Breacher(HackingTool):
    TITLE = "Breacher"
    DESCRIPTION = "Un buscador de paneles de administración avanzado escrito en Python."
    INSTALL_COMMANDS = ["git clone https://github.com/s0md3v/Breacher.git"]
    PROJECT_URL = "https://github.com/s0md3v/Breacher"

    def run(self):
        from config import get_tools_dir
        domain = Prompt.ask("Ingrese el dominio (ejemplo.com)")
        # Bug 3 fix: os.chdir() replaced with cwd= parameter
        subprocess.run(
            ["python3", "breacher.py", "-u", domain],
            cwd=str(get_tools_dir() / "Breacher"),
        )


class TheHarvester(HackingTool):
    TITLE = "theHarvester (OSINT)"
    DESCRIPTION = (
        "Recopila correos electrónicos, nombres, subdominios, IPs y URLs de fuentes públicas.\n"
        "Uso: theHarvester -d ejemplo.com -b all"
    )
    INSTALL_COMMANDS = [
        "git clone https://github.com/laramies/theHarvester.git",
        "cd theHarvester && pip install --user --break-system-packages -r requirements/base.txt",
    ]
    RUN_COMMANDS = ["cd theHarvester && python3 theHarvester.py -h"]
    PROJECT_URL = "https://github.com/laramies/theHarvester"


class Amass(HackingTool):
    TITLE = "Amass (Mapeo de superficie de ataque)"
    DESCRIPTION = (
        "Enumeración profunda de subdominios y mapeo de superficie de ataque.\n"
        "Uso: amass enum -d ejemplo.com"
    )
    SUPPORTED_OS = ["linux"]
    REQUIRES_GO = True
    INSTALL_COMMANDS = [
        "go install -v github.com/owasp-amass/amass/v4/...@master",
    ]
    RUN_COMMANDS = ["amass -h"]
    PROJECT_URL = "https://github.com/owasp-amass/amass"


class Masscan(HackingTool):
    TITLE = "Masscan (Escáner de puertos rápido)"
    DESCRIPTION = (
        "El escáner de puertos más rápido de internet: 10 millones de paquetes/seg.\n"
        "Uso: masscan -p1-65535 <IP> --rate=1000"
    )
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = ["sudo apt-get install -y masscan"]
    RUN_COMMANDS = ["masscan --help"]
    PROJECT_URL = "https://github.com/robertdavidgraham/masscan"


class RustScan(HackingTool):
    TITLE = "RustScan (Modern Port Scanner)"
    DESCRIPTION = (
        "Scans all 65k ports in 3 seconds, passes results to nmap automatically.\n"
        "Usage: rustscan -a <IP> -- -sV"
    )
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = [
        "curl -sLO https://github.com/RustScan/RustScan/releases/latest/download/rustscan_2.3.0_amd64.deb",
        "sudo dpkg -i rustscan_2.3.0_amd64.deb",
    ]
    RUN_COMMANDS = ["rustscan --help"]
    PROJECT_URL = "https://github.com/RustScan/RustScan"


class Holehe(HackingTool):
    TITLE = "Holehe (Email → Social Accounts)"
    DESCRIPTION = (
        "Check if an email address is registered on 120+ websites.\n"
        "Usage: holehe user@example.com"
    )
    INSTALL_COMMANDS = ["pip install --user --break-system-packages holehe"]
    PROJECT_URL = "https://github.com/megadose/holehe"

    def run(self):
        email = Prompt.ask("[bold cyan]Introduce el correo a investigar[/bold cyan]")
        console.print(f"[yellow][*] Escaneando {email}... por favor espera.[/] \n")
        
        # Ejecutamos holehe y capturamos la salida para procesar los links
        process = subprocess.run(["holehe", email], capture_output=True, text=True)
        print(process.stdout) # Mostramos el resultado original

        # Extraemos los sitios que tienen [+] y parecen dominios
        detected_sites = []
        for line in process.stdout.splitlines():
            if "[+]" in line and "." in line and "Email used" not in line:
                site = line.split("[+]")[-1].strip()
                detected_sites.append(site)

        if detected_sites:
            console.print(Panel(
                "\n".join([f"🔗 [bold green]https://www.{site}[/]" for site in detected_sites]),
                title="[bold green]Enlaces de Cuentas Detectadas[/]",
                border_style="green",
                box=box.ROUNDED
            ))
        else:
            console.print("[red][!] No se detectaron cuentas vinculadas.[/]")


class Maigret(HackingTool):
    TITLE = "Maigret (Username OSINT)"
    DESCRIPTION = (
        "Collect a dossier on a person by username across 3000+ sites.\n"
        "Usage: maigret <username>"
    )
    INSTALL_COMMANDS = ["pip install --user --break-system-packages maigret"]
    RUN_COMMANDS = ["maigret --help"]
    PROJECT_URL = "https://github.com/soxoj/maigret"


class PhoneInfoga(HackingTool):
    TITLE = "PhoneInfoga"
    DESCRIPTION = "Advanced information gathering & OSINT framework for phone numbers."
    INSTALL_COMMANDS = [
        "curl -sSL https://raw.githubusercontent.com/sundowndev/phoneinfoga/master/support/scripts/install | bash",
        "sudo mv ./phoneinfoga /usr/local/bin/phoneinfoga"
    ]
    PROJECT_URL = "https://github.com/sundowndev/phoneinfoga"

    def run(self):
        number = Prompt.ask("[bold cyan]Introduce el número (ej: +57300...) o nombre de usuario[/bold cyan]")
        subprocess.run(["phoneinfoga", "scan", "-n", number])
        Prompt.ask("\n[bold yellow]Presione Enter para volver al menú[/bold yellow]")


class Ignorant(HackingTool):
    TITLE = "Ignorant (Phone Number OSINT)"
    DESCRIPTION = "Check if a phone number is registered on various social media platforms."
    INSTALL_COMMANDS = ["pip install --user --break-system-packages ignorant"]
    PROJECT_URL = "https://github.com/megadose/ignorant"

    def run(self):
        raw_number = Prompt.ask("[bold cyan]Introduce el número[/bold cyan]")
        clean = raw_number.replace("+", "").strip()
        parts = clean.split()
        
        # Lógica inteligente para corregir el formato automáticamente
        if len(parts) == 1:
            if len(clean) == 10: # Caso: 3152738241 (Colombia)
                console.print("[yellow][*] Detectado número de 10 dígitos. Asumiendo +57 (Colombia)...[/yellow]")
                code, num = "57", clean
            elif len(clean) == 12: # Caso: 573152738241
                code, num = clean[:2], clean[2:]
            else:
                console.print("[red][!] No se pudo determinar el código de país. Usa espacio: '57 315...'[/red]")
                Prompt.ask("\n[bold yellow]Presione Enter para volver[/bold yellow]")
                return
        else:
            code, num = parts[0], parts[1]

        console.print(f"[green][*] Escaneando: {code} {num}[/green]")
        subprocess.run(["ignorant", code, num])
        Prompt.ask("\n[bold yellow]Presione Enter para volver al menú[/bold yellow]")


class Sherlock(HackingTool):
    TITLE = "Sherlock"
    DESCRIPTION = "Hunt down social media accounts by username across 75+ social networks."
    INSTALL_COMMANDS = [
        "git clone https://github.com/sherlock-project/sherlock.git",
        "cd sherlock && pip install -r requirements.txt"
    ]
    PROJECT_URL = "https://github.com/sherlock-project/sherlock"

    def run(self):
        from config import get_tools_dir
        username = Prompt.ask("Enter Username")
        subprocess.run(["python3", "sherlock", username], cwd=str(get_tools_dir() / "sherlock"))


class TrueCaller(HackingTool):
    TITLE = "TrueCaller OSINT"
    DESCRIPTION = "Identify phone numbers using TrueCaller's database. Requires login."
    INSTALL_COMMANDS = ["pip install --break-system-packages truecaller-py"]
    PROJECT_URL = "https://github.com/theofficialvicky/truecaller-py"

    def run(self):
        number = Prompt.ask("[bold cyan]Introduce el número a buscar[/bold cyan]")
        subprocess.run(["truecaller-py", "search", "-n", number])


class DiscordOSINT(HackingTool):
    TITLE = "Discord OSINT"
    DESCRIPTION = "Gather information about a Discord user, server, or token."
    INSTALL_COMMANDS = [
        "git clone https://github.com/mrm8488/Discord-OSINT.git",
        "cd Discord-OSINT && pip install --break-system-packages -r requirements.txt"
    ]
    PROJECT_URL = "https://github.com/mrm8488/Discord-OSINT"

    def run(self):
        from config import get_tools_dir
        subprocess.run(["python3", "main.py"], cwd=str(get_tools_dir() / "Discord-OSINT"))


class SmartRecon(HackingTool):
    TITLE = "Smart Recon (Orquestador Universal)"
    DESCRIPTION = "Flujo OSINT conectado: Teléfono ➔ Redes Sociales ➔ Email ➔ Username."

    def __init__(self):
        super().__init__(installable=False, runnable=True)

    def run(self):
        clear_screen()
        console.print(Panel(
            Text("Orquestador Smart Recon", justify="center", style="bold white"),
            style="bold magenta", box=box.DOUBLE
        ))

        target_type = Prompt.ask(
            "[bold cyan]¿Qué tipo de dato tienes?[/bold cyan]",
            choices=["telefono", "username", "email", "dominio"],
            default="telefono"
        )
        target_val = Prompt.ask(f"[bold cyan]Introduce el {target_type}[/bold cyan]")

        if target_type == "telefono":
            console.print("\n[bold yellow][*] Iniciando flujo para Teléfono...[/bold yellow]")
            # PhoneInfoga
            if Confirm.ask("¿Ejecutar PhoneInfoga?", default=True):
                subprocess.run(["phoneinfoga", "scan", "-n", target_val])
            # Ignorant
            if Confirm.ask("¿Verificar redes sociales con Ignorant?", default=True):
                subprocess.run(["ignorant", target_val])
            # TrueCaller
            if Confirm.ask("¿Buscar en TrueCaller?", default=True):
                subprocess.run(["truecaller-py", "search", "-n", target_val])

        elif target_type == "username":
            console.print("\n[bold yellow][*] Iniciando flujo para Username...[/bold yellow]")
            # Sherlock
            if Confirm.ask("¿Ejecutar Sherlock?", default=True):
                from config import get_tools_dir
                subprocess.run(["python3", "sherlock", target_val], cwd=str(get_tools_dir() / "sherlock"))
            # Maigret
            if Confirm.ask("¿Generar dossier con Maigret?", default=True):
                subprocess.run(["maigret", target_val])

        elif target_type == "email":
            console.print("\n[bold yellow][*] Iniciando flujo para Email...[/bold yellow]")
            # Holehe
            if Confirm.ask("¿Verificar cuentas con Holehe?", default=True):
                subprocess.run(["holehe", target_val])
            # Infoga
            if Confirm.ask("¿Ejecutar Infoga?", default=True):
                from config import get_tools_dir
                subprocess.run(["python3", "infoga.py", "-t", target_val], cwd=str(get_tools_dir() / "Infoga"))

        elif target_type == "dominio":
            console.print("\n[bold yellow][*] Iniciando flujo para Dominio...[/bold yellow]")
            # theHarvester
            if Confirm.ask("¿Ejecutar theHarvester?", default=True):
                from config import get_tools_dir
                subprocess.run(["python3", "theHarvester.py", "-d", target_val, "-b", "all"], cwd=str(get_tools_dir() / "theHarvester"))

        console.print("\n[bold green][+] Flujo de Smart Recon finalizado.[/bold green]")


class Httpx(HackingTool):
    TITLE = "httpx (HTTP Toolkit)"
    DESCRIPTION = (
        "Fast multi-purpose HTTP probing tool.\n"
        "Usage: httpx -l urls.txt -status-code -title -tech-detect"
    )
    REQUIRES_GO = True
    INSTALL_COMMANDS = [
        "go install -v github.com/projectdiscovery/httpx/cmd/httpx@latest",
    ]
    RUN_COMMANDS = ["httpx -h"]
    PROJECT_URL = "https://github.com/projectdiscovery/httpx"


class SpiderFoot(HackingTool):
    TITLE = "SpiderFoot (OSINT Automation)"
    DESCRIPTION = "Automates OSINT collection for threat intelligence and attack surface mapping."
    INSTALL_COMMANDS = ["pip install --user --break-system-packages spiderfoot"]
    RUN_COMMANDS = ["spiderfoot -h"]
    PROJECT_URL = "https://github.com/smicallef/spiderfoot"


class Subfinder(HackingTool):
    TITLE = "Subfinder (Subdomain Enumeration)"
    DESCRIPTION = "Fast passive subdomain enumeration using multiple sources."
    REQUIRES_GO = True
    INSTALL_COMMANDS = [
        "go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest",
    ]
    RUN_COMMANDS = ["subfinder -h"]
    PROJECT_URL = "https://github.com/projectdiscovery/subfinder"


class TruffleHog(HackingTool):
    TITLE = "TruffleHog (Secret Scanner)"
    DESCRIPTION = "Find, verify, and analyze leaked credentials across git repos, S3 buckets, filesystems."
    INSTALL_COMMANDS = ["pip install --user trufflehog"]
    RUN_COMMANDS = ["trufflehog --help"]
    PROJECT_URL = "https://github.com/trufflesecurity/trufflehog"


class Gitleaks(HackingTool):
    TITLE = "Gitleaks (Git Secret Scanner)"
    DESCRIPTION = "Fast secret scanner for git repos — detects hardcoded passwords, API keys, tokens."
    REQUIRES_GO = True
    INSTALL_COMMANDS = [
        "go install github.com/gitleaks/gitleaks/v8@latest",
    ]
    RUN_COMMANDS = ["gitleaks --help"]
    PROJECT_URL = "https://github.com/gitleaks/gitleaks"


class InformationGatheringTools(HackingToolsCollection):
    TITLE = "Herramientas de Recolección de Información"
    TOOLS = [
        NMAP(),
        Dracnmap(),
        PortScan(),
        Host2IP(),
        XeroSploit(),
        RedHawk(),
        ReconSpider(),
        IsItDown(),
        Infoga(),
        ReconDog(),
        Striker(),
        SecretFinder(),
        Shodan(),
        PortScannerRanger(),
        Breacher(),
        TheHarvester(),
        Amass(),
        Masscan(),
        RustScan(),
        Holehe(),
        Maigret(),
        PhoneInfoga(),
        Ignorant(),
        Sherlock(),
        TrueCaller(),
        DiscordOSINT(),
        SmartRecon(),
        Httpx(),
        SpiderFoot(),
        Subfinder(),
        TruffleHog(),
        Gitleaks(),
    ]

if __name__ == "__main__":
    tools = InformationGatheringTools()
    tools.show_options()
