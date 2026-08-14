import os
import shutil
import subprocess
from pathlib import Path
from core import HackingTool, console, Prompt

class TermuxNoRoot(HackingTool):
    TITLE = "Termux Setup & Suite (No-Root)"
    DESCRIPTION = "Herramientas y configuración optimizada para ejecutar Pandora y distribuciones Linux (PRoot) en Termux."
    
    def run(self):
        console.print("[bold magenta]======================================================[/bold magenta]")
        console.print("[bold yellow] 🤖 TERMUX OPTIMIZATION & PRoot SUITE — TAKIZAWA MOD[/bold yellow]")
        console.print("[bold magenta]======================================================[/bold magenta]")
        
        options = [
            ("1", "Instalar PRoot-Distro (Kali Linux / Ubuntu / Debian) + Atajos"),
            ("2", "Configurar Acceso a Almacenamiento Interno & Termux-API"),
            ("3", "Activar Repositorio TUR & Herramientas Nativas (Nmap, Sqlmap, Hydra)"),
            ("4", "Instalar Compiladores C/C++, Python-Dev y OpenSSL (Fix Pip Build)"),
            ("5", "Configurar Entorno Gráfico Desktop (XFCE4 + VNC Server)"),
            ("6", "Crear Lanzador Directo 'pandora' y Atajo Termux Widget"),
            ("7", "Aplicar Fixes de Codificación UTF-8, DNS y Pip Wheel"),
            ("8", "Volver al Menú Principal"),
        ]
        
        while True:
            console.print("")
            for num, desc in options:
                console.print(f"  [bold cyan][{num}][/bold cyan] {desc}")
            
            choice = Prompt.ask("\n[bold magenta]PANDORA TERMUX[/bold magenta] ╰─>", default="8").strip()
            
            if choice == "1":
                self._setup_proot()
            elif choice == "2":
                self._setup_storage_api()
            elif choice == "3":
                self._setup_tur_and_native_tools()
            elif choice == "4":
                self._setup_build_environment()
            elif choice == "5":
                self._setup_vnc_gui()
            elif choice == "6":
                self._create_launchers()
            elif choice == "7":
                self._apply_fixes()
            elif choice == "8" or choice.lower() in ("q", "quit", "exit"):
                break
            else:
                console.print("[red]Opción no válida.[/red]")

    def _setup_proot(self):
        console.print("\n[bold cyan][*] Instalando proot-distro...[/bold cyan]")
        subprocess.run(["pkg", "install", "proot-distro", "tar", "wget", "-y"], check=False)
        
        console.print("\n[yellow]Selecciona el sistema Linux a instalar en PRoot:[/yellow]")
        console.print("  [1] Kali Linux (Recomendado para Pentesting)")
        console.print("  [2] Ubuntu")
        console.print("  [3] Debian")
        distro_choice = Prompt.ask("Distribución", default="1")
        
        distro_name = "ubuntu"
        if distro_choice == "1":
            distro_name = "kali"
        elif distro_choice == "3":
            distro_name = "debian"
            
        console.print(f"[cyan][*] Instalando {distro_name} vía proot-distro...[/cyan]")
        subprocess.run(["proot-distro", "install", distro_name], check=False)
        
        # Crear script de atajo en $PREFIX/bin
        prefix = os.environ.get("PREFIX", "/data/data/com.termux/files/usr")
        bin_dir = Path(prefix) / "bin"
        shortcut = bin_dir / f"start-{distro_name}"
        shortcut.write_text(f"#!/bin/sh\nexec proot-distro login {distro_name} --user root \"$@\"\n")
        shortcut.chmod(0o755)
        
        console.print(f"[bold green][+] {distro_name.capitalize()} instalado correctamente![/bold green]")
        console.print(f"[green]    Para iniciar el contenedor en cualquier momento usa: [bold cyan]start-{distro_name}[/bold cyan][/green]")

    def _setup_storage_api(self):
        console.print("\n[bold cyan][*] Solicitando permisos de almacenamiento interno...[/bold cyan]")
        subprocess.run(["termux-setup-storage"], check=False)
        console.print("[dim]Revisa la pantalla de tu teléfono para conceder el permiso.[/dim]")
        
        console.print("\n[bold cyan][*] Instalando termux-api...[/bold cyan]")
        subprocess.run(["pkg", "install", "termux-api", "-y"], check=False)
        console.print("[bold green][+] Acceso a almacenamiento y Termux-API configurado.[/bold green]")

    def _setup_tur_and_native_tools(self):
        console.print("\n[bold cyan][*] Activando TUR (Termux User Repository)...[/bold cyan]")
        subprocess.run(["pkg", "install", "tur-repo", "-y"], check=False)
        
        console.print("\n[bold cyan][*] Instalando herramientas de seguridad nativas...[/bold cyan]")
        tools = ["nmap", "sqlmap", "hydra", "tshark", "git", "curl", "wget", "net-tools"]
        subprocess.run(["pkg", "install"] + tools + ["-y"], check=False)
        console.print("[bold green][+] Herramientas nativas instaladas con éxito.[/bold green]")

    def _setup_build_environment(self):
        console.print("\n[bold cyan][*] Instalando herramientas de compilación base (C/C++, Python-Dev, OpenSSL)...[/bold cyan]")
        pkgs = ["clang", "make", "python-dev", "libffi", "openssl", "libjpeg-turbo", "zlib", "binutils"]
        subprocess.run(["pkg", "install"] + pkgs + ["-y"], check=False)
        console.print("[bold green][+] Entorno de compilación listo. Ahora los paquetes pip se instalarán sin errores.[/bold green]")

    def _setup_vnc_gui(self):
        console.print("\n[bold cyan][*] Instalando repositorio X11, XFCE4 y TigerVNC...[/bold cyan]")
        subprocess.run(["pkg", "install", "x11-repo", "-y"], check=False)
        subprocess.run(["pkg", "install", "xfce4", "tigervnc", "dbus", "-y"], check=False)
        
        prefix = os.environ.get("PREFIX", "/data/data/com.termux/files/usr")
        bin_dir = Path(prefix) / "bin"
        vnc_script = bin_dir / "start-vnc"
        vnc_script.write_text(
            "#!/bin/sh\n"
            "export DISPLAY=:1\n"
            "vncserver -kill :1 2>/dev/null || true\n"
            "vncserver :1 -geometry 1280x720 -depth 24\n"
            "echo '[+] Servidor VNC iniciado en 127.0.0.1:5901'\n"
            "echo '[+] Conéctate desde tu app VNC Viewer con puerto 5901'\n"
        )
        vnc_script.chmod(0o755)
        console.print("[bold green][+] Entorno Gráfico XFCE4 + VNC instalado.[/bold green]")
        console.print("[green]    Escribe [bold cyan]start-vnc[/bold cyan] para iniciar el servidor GUI y conectarte con VNC Viewer.[/green]")

    def _create_launchers(self):
        prefix = os.environ.get("PREFIX", "/data/data/com.termux/files/usr")
        bin_dir = Path(prefix) / "bin"
        pandora_path = bin_dir / "pandora"
        
        pwd = os.getcwd()
        pandora_path.write_text(
            "#!/bin/sh\n"
            f"cd \"{pwd}\"\n"
            "python3 hackingtool.py \"$@\"\n"
        )
        pandora_path.chmod(0o755)
        
        # Shortcut widget directory
        shortcut_dir = Path.home() / ".shortcuts"
        shortcut_dir.mkdir(parents=True, exist_ok=True)
        widget_file = shortcut_dir / "Pandora.sh"
        widget_file.write_text(
            "#!/bin/sh\n"
            f"cd \"{pwd}\"\n"
            "python3 hackingtool.py\n"
        )
        widget_file.chmod(0o755)
        
        console.print(f"[bold green][+] Atajo 'pandora' creado en {pandora_path}[/bold green]")
        console.print(f"[bold green][+] Atajo Termux Widget creado en {widget_file}[/bold green]")
        console.print("[green]    Ahora puedes ejecutar Pandora desde cualquier carpeta escribiendo [bold cyan]pandora[/bold cyan][/green]")

    def _apply_fixes(self):
        console.print("\n[bold cyan][*] Aplicando fixes de entorno (UTF-8, DNS, Pip)...[/bold cyan]")
        bashrc = Path.home() / ".bashrc"
        content = bashrc.read_text() if bashrc.exists() else ""
        
        additions = []
        if "LANG=" not in content:
            additions.append("export LANG=en_US.UTF-8")
        if "LC_ALL=" not in content:
            additions.append("export LC_ALL=en_US.UTF-8")
            
        if additions:
            with open(bashrc, "a") as f:
                f.write("\n# Pandora Termux Fixes\n" + "\n".join(additions) + "\n")
            console.print("[green][+] Variables de entorno UTF-8 agregadas a ~/.bashrc[/green]")
        else:
            console.print("[dim]UTF-8 ya estaba configurado en ~/.bashrc[/dim]")

        # Upgrading pip & wheel
        subprocess.run(["python3", "-m", "pip", "install", "--upgrade", "pip", "setuptools", "wheel", "--break-system-packages"], check=False)
        console.print("[bold green][+] Optimizaciones de pip y locale aplicadas con éxito.[/bold green]")
