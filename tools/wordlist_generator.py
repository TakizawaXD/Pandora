import os
import subprocess

from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich import box

from core import HackingTool, HackingToolsCollection, console


class Cupp(HackingTool):
    TITLE = "Cupp"
    DESCRIPTION = "Common User Passwords Profiler: genera diccionarios personalizados basados en información del objetivo."
    INSTALL_COMMANDS = ["git clone https://github.com/Mebus/cupp.git"]
    RUN_COMMANDS = ["cd cupp && python3 cupp.py -i"]
    PROJECT_URL = "https://github.com/Mebus/cupp"

    def show_info(self):
        panel = Panel(
            f"[bold purple]{self.TITLE}[/bold purple]\n\n"
            f"[cyan]{self.DESCRIPTION}[/cyan]\n\n"
            f"[green]Repository:[/green] [underline blue]{self.PROJECT_URL}[/underline blue]",
            border_style="purple",
            box=box.ROUNDED,
        )
        console.print(panel)


class WlCreator(HackingTool):
    TITLE = "Creador de Diccionarios"
    DESCRIPTION = "WlCreator es un programa en C que puede crear todas las posibilidades" \
                  " de contraseñas,\n y puedes elegir Longitud, Minúsculas, " \
                  "Mayúsculas, Números y Caracteres Especiales."
    INSTALL_COMMANDS = ["git clone https://github.com/Z4nzu/wlcreator.git"]
    RUN_COMMANDS = [
        "cd wlcreator && sudo gcc -o wlcreator wlcreator.c && ./wlcreator 5"]
    PROJECT_URL = "https://github.com/Z4nzu/wlcreator"

    def show_info(self):
        panel = Panel(
            f"[bold purple]{self.TITLE}[/bold purple]\n\n"
            f"[cyan]{self.DESCRIPTION}[/cyan]\n\n"
            f"[green]Repository:[/green] [underline blue]{self.PROJECT_URL}[/underline blue]",
            border_style="purple",
            box=box.ROUNDED,
        )
        console.print(panel)


class GoblinWordGenerator(HackingTool):
    TITLE = "Goblin WordGenerator"
    DESCRIPTION = "Generador de diccionarios Goblin"
    INSTALL_COMMANDS = [
        "git clone https://github.com/UndeadSec/GoblinWordGenerator.git"]
    RUN_COMMANDS = ["cd GoblinWordGenerator && python3 goblin.py"]
    PROJECT_URL = "https://github.com/UndeadSec/GoblinWordGenerator.git"

    def show_info(self):
        panel = Panel(
            f"[bold purple]{self.TITLE}[/bold purple]\n\n"
            f"[cyan]{self.DESCRIPTION}[/cyan]\n\n"
            f"[green]Repository:[/green] [underline blue]{self.PROJECT_URL}[/underline blue]",
            border_style="purple",
            box=box.ROUNDED,
        )
        console.print(panel)


class showme(HackingTool):
    TITLE = "Lista de contraseñas (1.4 mil millones de contraseñas en texto plano)"
    DESCRIPTION = "Esta herramienta te permite realizar OSINT y reconocimiento sobre " \
                  "una organización o individuo. Permite buscar entre " \
                  "1.4 mil millones de credenciales en texto plano que fueron filtradas como " \
                  "parte de BreachCompilation. Esta base de datos hace que " \
                  "encontrar contraseñas sea más rápido y fácil que nunca."
    INSTALL_COMMANDS = [
        "git clone https://github.com/Viralmaniar/SMWYG-Show-Me-What-You-Got.git",
        "cd SMWYG-Show-Me-What-You-Got && pip3 install -r requirements.txt"
    ]
    RUN_COMMANDS = ["cd SMWYG-Show-Me-What-You-Got && python SMWYG.py"]
    PROJECT_URL = "https://github.com/Viralmaniar/SMWYG-Show-Me-What-You-Got"

    def show_info(self):
        panel = Panel(
            f"[bold purple]{self.TITLE}[/bold purple]\n\n"
            f"[cyan]{self.DESCRIPTION}[/cyan]\n\n"
            f"[green]Repository:[/green] [underline blue]{self.PROJECT_URL}[/underline blue]",
            border_style="purple",
            box=box.ROUNDED,
        )
        console.print(panel)


class Hashcat(HackingTool):
    TITLE = "Hashcat (Crackeador de Contraseñas)"
    DESCRIPTION = (
        "La herramienta de recuperación de contraseñas por GPU/CPU más rápida del mundo: admite más de 300 tipos de hashes.\n"
        "Uso: hashcat -m 0 -a 0 hashes.txt diccionario.txt"
    )
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = ["sudo apt-get install -y hashcat"]
    RUN_COMMANDS = ["hashcat --help"]
    PROJECT_URL = "https://github.com/hashcat/hashcat"


class JohnTheRipper(HackingTool):
    TITLE = "John the Ripper"
    DESCRIPTION = (
        "Herramienta de auditoría de seguridad y recuperación de contraseñas de código abierto.\n"
        "Uso: john --wordlist=diccionario.txt archivo_de_hashes"
    )
    SUPPORTED_OS = ["linux"]
    INSTALL_COMMANDS = ["sudo apt-get install -y john"]
    RUN_COMMANDS = ["john --help"]
    PROJECT_URL = "https://github.com/openwall/john"


class Haiti(HackingTool):
    TITLE = "haiti (Identificador de tipo de Hash)"
    DESCRIPTION = (
        "Identifica tipos de hash: admite más de 300 algoritmos.\n"
        "Uso: haiti <hash>"
    )
    REQUIRES_RUBY = True
    INSTALL_COMMANDS = ["gem install haiti-hash"]
    RUN_COMMANDS = ["haiti --help"]
    PROJECT_URL = "https://github.com/noraj/haiti"


class WordlistGeneratorTools(HackingToolsCollection):
    TITLE = "Generador de Diccionarios (Wordlists)"
    TOOLS = [
        Cupp(),
        WlCreator(),
        GoblinWordGenerator(),
        showme(),
        Hashcat(),
        JohnTheRipper(),
        Haiti(),
    ]

    def show_info(self):
        header = Panel(f"[bold white on purple] {self.TITLE} [/bold white on purple]",
                       border_style="purple", box=box.DOUBLE)
        console.print(header)
        table = Table(box=box.SIMPLE, show_header=True, header_style="bold purple")
        table.add_column("#", justify="center", style="cyan", width=4)
        table.add_column("Tool", style="bold")
        table.add_column("Description", style="dim", overflow="fold")

        for idx, t in enumerate(self.TOOLS, start=1):
            desc = getattr(t, "DESCRIPTION", "") or ""
            table.add_row(str(idx), t.TITLE, desc)

        table.add_row("[red]99[/red]", "[bold red]Salir[/bold red]", "Volver al menú anterior")
        console.print(table)

if __name__ == "__main__":
    tools = WordlistGeneratorTools()
    tools.show_info()
    tools.show_options()
