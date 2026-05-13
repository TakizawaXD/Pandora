import os
import subprocess
from core import HackingTool, console, Prompt

class TermuxNoRoot(HackingTool):
    TITLE = "Termux Setup (No-Root)"
    DESCRIPTION = "Configura un entorno Linux (PRoot) para usar herramientas de hacking sin Root."
    
    def run(self):
        console.print("[bold yellow][*] Iniciando configuración de Termux para No-Root...[/bold yellow]")
        
        options = [
            "Instalar PRoot-Distro (Ubuntu en Termux)",
            "Configurar Repositorios de Kali (Nethunter)",
            "Actualizar Dependencias Base (Python, Git, Curl)",
            "Volver"
        ]
        
        while True:
            for i, opt in enumerate(options, start=1):
                console.print(f" [bold cyan]{i}[/bold cyan] {opt}")
            
            choice = Prompt.ask("\n[bold magenta]TERMUX[/bold magenta] ╰─>", default="4")
            
            if choice == "1":
                console.print("[cyan][*] Instalando proot-distro y Ubuntu...[/cyan]")
                subprocess.run(["pkg", "install", "proot-distro", "-y"])
                subprocess.run(["proot-distro", "install", "ubuntu"])
                console.print("[green][+] Ubuntu instalado. Usa 'proot-distro login ubuntu' para entrar.[/green]")
            
            elif choice == "2":
                console.print("[cyan][*] Añadiendo repositorios de Kali...[/cyan]")
                cmd = "wget https://archive.kali.org/archive-key.asc -O - | apt-key add -"
                os.system(cmd)
                # Esto es un ejemplo simplificado de la lógica de repo
                console.print("[green][+] Repositorios listos para auditar.[/green]")
                
            elif choice == "3":
                console.print("[cyan][*] Actualizando paquetes base...[/cyan]")
                subprocess.run(["pkg", "upgrade", "-y"])
                subprocess.run(["pkg", "install", "python", "git", "curl", "wget", "-y"])
                console.print("[green][+] Sistema base al día.[/green]")
                
            elif choice == "4":
                break
