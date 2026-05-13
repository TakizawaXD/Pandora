#!/usr/bin/env python3
import sys

# ── Python version guard ──────────────────────────────────────────────────────
if sys.version_info < (3, 10):
    print(f"[ERROR] Python 3.10 or newer is required.")
    sys.exit(1)

import os
import platform
import socket
import datetime
import random
import webbrowser
import subprocess
from itertools import zip_longest

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.align import Align
from rich.text import Text
from rich import box
from rich.rule import Rule
from rich.columns import Columns

from core import HackingToolsCollection, clear_screen, console
from constants import VERSION_DISPLAY, REPO_WEB_URL
from config import get_tools_dir
from tools.anonsurf import AnonSurfTools
from tools.ddos import DDOSTools
from tools.exploit_frameworks import ExploitFrameworkTools
from tools.forensics import ForensicTools
from tools.information_gathering import InformationGatheringTools
from tools.other_tools import OtherTools
from tools.payload_creator import PayloadCreatorTools
from tools.phishing_attack import PhishingAttackTools
from tools.post_exploitation import PostExploitationTools
from tools.remote_administration import RemoteAdministrationTools
from tools.reverse_engineering import ReverseEngineeringTools
from tools.sql_injection import SqlInjectionTools
from tools.steganography import SteganographyTools
from tools.tool_manager import ToolManager
from tools.web_attack import WebAttackTools
from tools.wireless_attack import WirelessAttackTools
from tools.wordlist_generator import WordlistGeneratorTools
from tools.xss_attack import XSSAttackTools
from tools.active_directory import ActiveDirectoryTools
from tools.cloud_security import CloudSecurityTools
from tools.mobile_security import MobileSecurityTools
from tools.camera_attack import CameraAttackTools
from tools.termux_support import TermuxNoRoot

# ── Tool registry ──────────────────────────────────────────────────────────────

tool_definitions = [
    ("Herramientas de Anonimato",           "🛡 ", "Anonimato"),
    ("Herramientas de Recolección de Información", "🔍",  "Recolección de Info"),
    ("Herramientas Forenses",              "🕵 ", "Forenses"),
    ("Herramientas de Esteganografía",     "🖼 ", "Esteganografía"),
    ("Herramientas de Inyección SQL",      "🧩",  "Inyección SQL"),
    ("Herramientas de Ataque Phishing",    "🎣",  "Ataque Phishing"),
    ("Herramientas de Ataque Web",         "🌐",  "Ataque Web"),
    ("Herramientas de Ataque XSS",         "💥",  "Ataque XSS"),
    ("Herramientas de Ataque de Cámara",    "📷",  "Ataque de Cámara"),
    ("Herramientas de Creación de Payloads", "📦",  "Creación Payloads"),
    ("Herramientas de Ataque Inalámbrico", "📶",  "Ataque Wireless"),
    ("Herramientas de Ataque DDOS",        "⚡",  "Ataque DDOS"),
    ("Herramientas de Active Directory",   "🏢",  "Active Directory"),
    ("Herramientas de Seguridad en la Nube", "☁ ",  "Seguridad Cloud"),
    ("Soporte Termux (No-Root)",           "🤖",  "Termux Setup"),
    ("Herramientas de Seguridad Móvil",    "📱",  "Seguridad Móvil"),
    ("Otras Herramientas",                 "✨",  "Otras Herramientas"),
    ("Generador de Diccionarios",          "📚",  "Generador Wordlist"),
    ("Herramientas de Post-Explotación",   "🔧",  "Post-Explotación"),
    ("Frameworks de Explotación",          "🧰",  "Exploit Framework"),
    ("Herramientas de Ingeniería Inversa", "🔁",  "Ingeniería Inversa"),
    ("Herramientas de Administración Remota (RAT)", "🖥 ", "Admin Remota (RAT)"),
    ("Update or Uninstall | Pandora",      "♻ ",  "Update / Uninstall"),
]

all_tools = [
    AnonSurfTools(), InformationGatheringTools(), ForensicTools(), SteganographyTools(),
    SqlInjectionTools(), PhishingAttackTools(), WebAttackTools(), XSSAttackTools(),
    CameraAttackTools(), PayloadCreatorTools(), WirelessAttackTools(), DDOSTools(),
    ActiveDirectoryTools(), CloudSecurityTools(), TermuxNoRoot(), MobileSecurityTools(),
    OtherTools(), WordlistGeneratorTools(), PostExploitationTools(), ExploitFrameworkTools(),
    ReverseEngineeringTools(), RemoteAdministrationTools(), ToolManager(),
]

def _collect_all_tools():
    from core import HackingTool, HackingToolsCollection
    results = []
    def _walk(items, parent_title=""):
        for item in items:
            if isinstance(item, HackingToolsCollection):
                _walk(item.TOOLS, item.TITLE)
            elif isinstance(item, HackingTool):
                results.append((item, parent_title))
    _walk(all_tools)
    return results

def _build_header():
    width = console.width
    is_mobile = width < 70
    
    try:
        from os_detect import CURRENT_OS
        os_info = f"{CURRENT_OS.system_pretty}"
    except Exception:
        os_info = platform.system()

    now = datetime.datetime.now().strftime("%H:%M")
    
    # ASCII Art selection based on width
    if is_mobile:
        ascii_art = "[bold magenta]  P A N D O R A  [/bold magenta]"
    else:
        ascii_art = """[bold magenta]
    ██████╗  █████╗ ███╗   ██╗██████╗  ██████╗ ██████╗  █████╗ 
    ██╔══██╗██╔══██╗████╗  ██║██╔══██╗██╔═══██╗██╔══██╗██╔══██╗
    ██████╔╝███████║██╔██╗ ██║██║  ██║██║   ██║██████╔╝███████║
    ██╔═══╝ ██╔══██║██║╚██╗██║██║  ██║██║   ██║██╔══██╗██╔══██║
    ██║     ██║  ██║██║ ╚████║██████╔╝╚██████╔╝██║  ██║██║  ██║
    ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═══╝╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝[/bold magenta]"""

    subtitle = f"📡 {os_info} | ⏰ {now} | [bold yellow]TAKIZAWA[/bold yellow]"
    return Panel(Align.center(ascii_art), subtitle=subtitle, border_style="bold magenta", box=box.ROUNDED)

def build_menu():
    clear_screen()
    console.print(_build_header())
    
    width = console.width
    is_mobile = width < 80

    groups = [
        ("📡 RECON & OSINT", range(1, 5), "cyan"),
        ("💥 ATAQUE & WEB", range(5, 11), "red"),
        ("🌐 REDES & WIFI", range(11, 15), "green"),
        ("🤖 TERMUX (NO-ROOT)", range(15, 18), "magenta"),
        ("🛠 SISTEMA & EXTRAS", range(18, 23), "yellow")
    ]

    group_panels = []
    for title, indices, color in groups:
        table = Table(show_header=False, box=None, expand=True, padding=(0, 1))
        table.add_column("n", style=f"bold {color}", width=3)
        table.add_column("i", width=3)
        table.add_column("t", style="white")
        
        for idx in indices:
            if idx <= len(tool_definitions):
                _, icon, label = tool_definitions[idx - 1]
                table.add_row(str(idx), icon, label)
        
        group_panels.append(Panel(table, title=f"[bold {color}]{title}[/bold {color}]", border_style=f"dim {color}"))

    if is_mobile:
        # Vertical stacking for mobile
        for p in group_panels:
            console.print(p)
    else:
        # Multi-column for desktop
        console.print(Columns([group_panels[0], group_panels[1]], expand=True))
        console.print(Columns([group_panels[2], group_panels[3]], expand=True))
        console.print(group_panels[4])

    tm_num = len(tool_definitions)
    update_def = tool_definitions[-1]
    console.print(Rule(style="dim magenta"))
    console.print(Align.center(f"[bold magenta]{tm_num}[/bold magenta] {update_def[1]} [magenta]{update_def[2]}[/magenta] [dim]|[/dim] [cyan]/search[/cyan] [cyan]q[/cyan][dim]uit[/dim]"))

def search_tools(query=None):
    if query is None:
        query = Prompt.ask("[bold cyan]/ Search[/bold cyan]", default="").strip().lower()
    else:
        query = query.lower()
    if not query: return
    
    matches = []
    for tool, cat in _collect_all_tools():
        if query in tool.TITLE.lower() or query in (tool.DESCRIPTION or "").lower():
            matches.append((tool, cat))
    
    if not matches:
        console.print("[dim]No se encontraron herramientas.[/dim]")
        return

    table = Table(title=f"Resultados para '{query}'", box=box.ROUNDED)
    table.add_column("No.", style="cyan")
    table.add_column("Herramienta", style="yellow")
    table.add_column("Categoría", style="magenta")
    for i, (tool, cat) in enumerate(matches, start=1):
        table.add_row(str(i), tool.TITLE, cat)
    console.print(table)
    
    sel = Prompt.ask("[bold cyan]Seleccione[/bold cyan]", default="99")
    if sel.isdigit() and 1 <= int(sel) <= len(matches):
        matches[int(sel)-1][0].show_options()

def interact_menu():
    while True:
        try:
            build_menu()
            choice = Prompt.ask("[bold magenta]PANDORA[/bold magenta] ╰─>", default="").strip().lower()
            
            if not choice: continue
            if choice in ("q", "exit", "quit"): break
            if choice.startswith("/"):
                search_tools(choice[1:])
                continue
            
            if choice.isdigit():
                idx = int(choice)
                if 1 <= idx <= len(all_tools):
                    all_tools[idx-1].show_options()
                else:
                    console.print("[red]Opción inválida[/red]")
            else:
                console.print("[red]Entrada no reconocida. Usa números o / para buscar.[/red]")
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    get_tools_dir()
    interact_menu()
