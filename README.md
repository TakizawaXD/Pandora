<div align="center">

<img src="images/logo.svg" alt="Pandora Prime" width="110">

# PANDORA PRIME

### Suite de Ciberseguridad — Panel de Control Web v3.0.0 Prime Edition

<p><b>Plataforma todo-en-uno de pentesting, War Room multi-agente de IA y espacios de trabajo interactivos por herramienta.</b></p>

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Backend-Flask_SSE-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![JavaScript](https://img.shields.io/badge/Frontend-Vanilla_JS_SPA-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/)
[![Responsive](https://img.shields.io/badge/UI-App_Movil_Responsive-00f3ff?style=for-the-badge)](#)
[![AI](https://img.shields.io/badge/IA-5_Personas-ff007f?style=for-the-badge)](#)
[![License](https://img.shields.io/badge/Licencia-MIT-8a2be2?style=for-the-badge)](LICENSE)

</div>

---

## Tabla de Contenido

| Sección | Descripción |
| :--- | :--- |
| [Descripción general](#descripcion-general) | Qué es Pandora Prime y para qué sirve |
| [Capturas](#capturas) | Panel de control, herramienta, consola y vista móvil |
| [Novedades v3.0.0](#novedades-de-la-edicion-prime-v300) | Cambios de la edición Prime |
| [Inicio rápido](#inicio-rapido) | Puesta en marcha en pocos comandos |
| [Autoactualización](#autoactualizacion) | Cómo el sistema se mantiene al día |
| [Mapa de arquitectura](#mapa-de-arquitectura) | Diagrama cliente-servidor-sistema |
| [Mapa de flujo de ejecución (SSE)](#mapa-de-flujo-de-ejecucion-sse) | Cómo viaja la salida en tiempo real |
| [Mapa de navegación](#mapa-de-navegacion-de-la-interfaz) | Recorrido de la interfaz |
| [Mapa de categorías](#mapa-de-categorias) | Organización de las herramientas |
| [Referencia de la API](#referencia-de-la-api-rest--sse) | Endpoints REST y streaming |
| [Instalación por plataforma](#instalacion-por-plataforma) | Linux, Windows y Termux |
| [Estructura del proyecto](#estructura-del-proyecto) | Árbol de archivos |
| [Pila tecnológica](#pila-tecnologica) | Tecnologías empleadas |
| [Aviso legal](#aviso-legal) | Uso ético y autorizado |

---

## Descripción general

**Pandora Prime** es una plataforma integral de ciberseguridad, pentesting y respuesta a incidentes construida sobre la base de `hackingtool`. La edición **v3.0.0 Prime** moderniza por completo la interfaz y la convierte en un panel de control web que se maneja íntegramente con botones, sin necesidad de escribir comandos a mano.

Características principales:

- **Operación por botones.** Cada herramienta se instala y se ejecuta desde su propia página con presets tácticos y un generador de comandos en tiempo real.
- **Estética tecnológica tipo HUD.** Fondo de rejilla, esquinas tipo instrumento y tipografía monoespaciada para datos.
- **Modal de consola.** La salida de instalación y ejecución se transmite en vivo mediante Server-Sent Events.
- **Instalación por herramienta.** Cada herramienta muestra "Instalar" o "Ejecutar" según su estado real en el sistema.
- **Diseño responsive tipo aplicación móvil.** Menú lateral deslizante y barra de navegación inferior en teléfonos.
- **Asistente de IA con 5 personas** y **War Room multi-agente** para informes coordinados.
- **Más de 200 herramientas** organizadas en 23 categorías, con soporte para Linux, Windows y Termux (Android).

---

## Capturas

<div align="center">

**Panel de Control (Escritorio)**

<img src="images/prime/dashboard.jpg" alt="Pandora Prime - Panel de control" width="90%">

**Página Dedicada por Herramienta — Opciones con Botones**

<img src="images/prime/tool-page.jpg" alt="Pandora Prime - Pagina de herramienta" width="90%">

**Modal de Consola — Salida de Ejecución en Vivo (SSE)**

<img src="images/prime/console.jpg" alt="Pandora Prime - Consola de ejecucion" width="90%">

**Aplicación Móvil — Barra Inferior y Menú Lateral**

<img src="images/prime/mobile.jpg" alt="Pandora Prime - Vista movil" width="300">

</div>

---

## Novedades de la Edición Prime (v3.0.0)

| Área | Antes (v2.0.0) | Ahora (v3.0.0 Prime) |
| :--- | :--- | :--- |
| Marca | Pandora Framework | Pandora Prime |
| Salida de ejecución | Terminal flotante inferior con entrada de comandos | Modal de consola limpio, solo lectura, abierto bajo demanda |
| Modelo de uso | Mixto (comandos a mano + botones) | Totalmente por botones |
| Instalación | Variada | Por herramienta, según estado real |
| Estética | Glassmorphism oscuro | HUD tecnológico: rejilla, corchetes, numerales monoespaciados |
| Móvil | Rejilla adaptada | Aplicación: menú lateral deslizante + barra de navegación inferior |
| Primer uso | — | Guía de inicio rápido de 3 pasos |

Se conservan el **router SPA por hash** (`#tool/<tool_id>`), el **motor de streaming SSE**, el **escuadrón de IA de 5 personas** y el **War Room multi-agente**.

---

## Inicio rápido

```bash
# 1. Clonar el repositorio
git clone https://github.com/TakizawaXD/Pandora.git
cd Pandora

# 2. Instalar las dependencias de Python
pip install -r requirements.txt

# 3. Arrancar el panel
python server.py
```

Abrir en el navegador: **http://127.0.0.1:5000**

> En Windows, si `git clone` falla por rutas largas, clona en una carpeta corta (por ejemplo `C:\Pandora`) o ejecuta antes `git config --global core.longpaths true`.

---

## Mapa de arquitectura

Pandora Prime usa una arquitectura cliente-servidor desacoplada: una SPA en el navegador, un motor Flask con streaming SSE y el conjunto de herramientas del sistema operativo.

```mermaid
flowchart TB
    subgraph CLIENT["Cliente - Navegador (SPA)"]
        UI1["Grid y Categorias<br/>Filtros y busqueda"]
        UI2["Pagina por Herramienta<br/>#tool/&lt;id&gt;"]
        UI3["Modal de Consola<br/>Salida en vivo"]
        UI4["War Room y Chat IA<br/>5 Personas"]
    end

    subgraph SERVER["Servidor - Motor Flask"]
        S1["server.py<br/>REST + SSE Stream"]
        S2["os_detect.py<br/>Linux / Termux / Root"]
        S3["hackingtool.py<br/>Catalogo 200+ herramientas"]
    end

    subgraph SYS["Sistema Operativo / Toolkit"]
        T1["Nmap"]
        T2["SQLMap"]
        T3["Aircrack-ng"]
        T4["Hydra"]
        T5["theHarvester"]
    end

    CLIENT -->|"HTTP REST / EventSource (SSE)"| SERVER
    SERVER -->|"subprocess stdout / stderr"| SYS
    SYS -.->|"linea a linea"| SERVER
    SERVER -.->|"data: output"| CLIENT
```

---

## Mapa de flujo de ejecución (SSE)

Cuando el usuario pulsa Instalar o Ejecutar, la salida del proceso se transmite línea por línea al modal de consola mediante Server-Sent Events.

```mermaid
sequenceDiagram
    participant U as Usuario
    participant B as Navegador (app.js)
    participant F as Flask (server.py)
    participant P as Proceso del SO
    U->>B: Pulsa "Instalar" o "Ejecutar"
    B->>F: POST /api/tools/ID/run
    F->>P: subprocess.Popen(comando)
    loop Streaming en vivo
        P-->>F: stdout / stderr (linea)
        F-->>B: data: { output }
        B-->>U: Render en el Modal de Consola
    end
    P-->>F: Proceso finalizado (exit code)
    F-->>B: data: [DONE]
    B-->>U: Estado "FINALIZADO"
```

---

## Mapa de navegación de la interfaz

Todo el recorrido se hace con botones; el router SPA cambia de vista sin recargar la página.

```mermaid
flowchart LR
    Start([Inicio]) --> Dash["Dashboard<br/>Grid de herramientas"]
    Dash -->|"Abrir Pagina"| Tool["Pagina de Herramienta<br/>#tool/&lt;id&gt;"]
    Tool -->|"Volver"| Dash
    Dash -->|"Instalar / Ejecutar"| Console["Modal de Consola (SSE)"]
    Tool -->|"Ejecutar"| Console
    Dash -->|"Pandora AI"| AI["Chat IA<br/>5 Personas"]
    Dash -->|"War Room"| War["Informe Multi-Agente"]
    Console -->|"Cerrar"| Dash

    subgraph MOBILE["En movil"]
        Nav["Barra inferior:<br/>Herramientas · Categorias · Buscar · IA"]
        Drawer["Menu lateral deslizante<br/>de categorias"]
    end
```

---

## Mapa de categorías

Las más de 200 herramientas están agrupadas en 23 categorías operativas.

```mermaid
flowchart TB
    ROOT["PANDORA PRIME<br/>23 categorias · 200+ herramientas"]

    ROOT --> G1["Reconocimiento"]
    ROOT --> G2["Ataques a Aplicaciones Web"]
    ROOT --> G3["Redes Inalambricas"]
    ROOT --> G4["Explotacion y Post-Explotacion"]
    ROOT --> G5["Anonimato y Evasion"]
    ROOT --> G6["Forense y Esteganografia"]
    ROOT --> G7["Ingenieria Social"]
    ROOT --> G8["Utilidades y Payloads"]

    G1 --> G1a["Recoleccion de Informacion"]
    G1 --> G1b["Enumeracion de Red"]
    G2 --> G2a["Inyeccion SQL"]
    G2 --> G2b["XSS"]
    G2 --> G2c["Crawling Web"]
    G3 --> G3a["Ataques WiFi"]
    G3 --> G3b["Jamming"]
    G4 --> G4a["Frameworks de Exploits"]
    G4 --> G4b["Administracion Remota"]
    G5 --> G5a["Anonsurf / Proxy"]
    G6 --> G6a["Analisis Forense"]
    G6 --> G6b["Esteganografia"]
    G7 --> G7a["Phishing"]
    G7 --> G7b["Ataque de Camara"]
    G8 --> G8a["Generador de Wordlists"]
    G8 --> G8b["Creador de Payloads"]
```

---

## Autoactualización

Pandora Prime se mantiene siempre al día con el repositorio oficial de forma automática. El mecanismo actúa en tres niveles:

1. **Al arrancar.** El lanzador `start_dashboard.sh` ejecuta un `git pull --ff-only` antes de iniciar el servidor, de modo que cada ejecución usa la última versión.
2. **En segundo plano.** El servidor lanza un vigilante que comprueba el remoto periódicamente (cada 30 minutos por defecto) y marca si hay una versión nueva.
3. **Desde la interfaz.** La cabecera muestra una insignia de estado:
   - `Actualizado` (verde): la copia está al día. Al hacer clic, fuerza una comprobación.
   - `Actualizar (N)` (magenta pulsante): hay `N` commits nuevos. Al hacer clic, aplica la actualización en vivo (streaming SSE en el modal de consola) y ofrece recargar.
   - `Sin git`: la copia no es un repositorio git (descarga ZIP); clónalo con `git clone` para habilitar la autoactualización.

| Variable de entorno | Valor por defecto | Descripción |
| :--- | :--- | :--- |
| `PANDORA_AUTO_UPDATE` | `1` | Pon `0` para desactivar la autoactualización por completo. |
| `PANDORA_UPDATE_INTERVAL` | `1800` | Segundos entre comprobaciones del vigilante en segundo plano. |

Endpoints relacionados: `GET /api/update/status`, `POST /api/update/check`, `POST /api/update/apply` (ver la tabla siguiente).

---

## Referencia de la API REST / SSE

El backend expone los siguientes endpoints HTTP/JSON y de streaming:

| Método | Endpoint | Tipo | Descripción |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/system` | JSON | Información de sistema operativo, arquitectura, Python y estado de proxy/IP. |
| `GET` | `/api/categories` | JSON | Categorías con contadores de instaladas y totales. |
| `GET` | `/api/tools` | JSON | Catálogo completo con filtros de búsqueda, categoría y estado. |
| `GET` | `/api/tools/<tool_id>` | JSON | Detalle y configuración de una herramienta. |
| `POST` | `/api/tools/<tool_id>/run` | SSE | Ejecuta la herramienta; acepta `{ "args": "..." }`. |
| `POST` | `/api/tools/<tool_id>/install` | SSE | Ejecuta los comandos de instalación. |
| `POST` | `/api/tools/<tool_id>/update` | SSE | Actualiza el repositorio con `git pull`. |
| `POST` | `/api/exec` | SSE | Ejecuta un comando concreto (usado por las tácticas de la IA). |
| `POST` | `/api/ai/chat` | JSON | Consulta a una persona de IA específica. |
| `POST` | `/api/ai/agency-briefing` | JSON | Genera el informe multi-agente del War Room. |
| `GET` | `/api/ai/personas` | JSON | Lista las 5 personas de IA disponibles. |
| `GET` | `/api/update/status` | JSON | Estado de actualización en caché (sin tocar la red). |
| `POST` | `/api/update/check` | JSON | Fuerza una comprobación contra el remoto. |
| `POST` | `/api/update/apply` | SSE | Aplica la actualización (`git pull --ff-only`) en vivo. |

---

## Instalación por plataforma

### Linux (Kali, Ubuntu, Debian, Parrot)

```bash
git clone https://github.com/TakizawaXD/Pandora.git
cd Pandora
pip install -r requirements.txt
bash start_dashboard.sh      # o: python server.py
```

### Windows

```powershell
git config --global core.longpaths true
git clone https://github.com/TakizawaXD/Pandora.git
cd Pandora
pip install -r requirements.txt
python server.py
```

### Termux (Android, sin root)

Instala Termux desde [F-Droid](https://f-droid.org/es/packages/com.termux/) (la versión de Google Play está obsoleta y da errores). Luego ejecuta los bloques en orden.

**Paso 1 — Actualizar Termux e instalar lo básico**

```bash
pkg update -y && pkg upgrade -y
pkg install -y python git
```

**Paso 2 — (Opcional) Permitir abrir el navegador y el almacenamiento**

```bash
pkg install -y termux-api psmisc
termux-setup-storage
```

`termux-api` permite que el panel abra el navegador solo; `psmisc` aporta `fuser` para liberar el puerto. Son opcionales: si no los instalas, abre la URL a mano (Paso 5).

**Paso 3 — Clonar el proyecto**

```bash
git clone https://github.com/TakizawaXD/Pandora.git
cd Pandora
```

**Paso 4 — Instalar dependencias de Python**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Paso 5 — Arrancar el panel**

```bash
python server.py
```

Deja esta terminal abierta y, en el navegador de Android (Chrome, Firefox, etc.), abre:

```
http://127.0.0.1:5000
```

> Como alternativa puedes usar el lanzador, que verifica dependencias, libera el puerto 5000 e intenta abrir el navegador automáticamente: `bash start_dashboard.sh`

**Comando todo-en-uno (copiar y pegar)**

```bash
pkg update -y && pkg upgrade -y && pkg install -y python git && \
git clone https://github.com/TakizawaXD/Pandora.git && cd Pandora && \
python -m pip install --upgrade pip && pip install -r requirements.txt && \
python server.py
```

**Solución de problemas en Termux**

| Síntoma | Causa | Solución |
| :--- | :--- | :--- |
| `pkg: command not found` | No estás en Termux (F-Droid) | Instala Termux desde F-Droid, no desde Play Store |
| `pip: command not found` | pip no inicializado | Ejecuta `python -m ensurepip` y repite el Paso 4 |
| `Address already in use` (puerto 5000) | Una instancia previa sigue activa | `pkill -f server.py` y vuelve a arrancar |
| El navegador no abre solo | Falta `termux-api` o la app Termux:API | Abre `http://127.0.0.1:5000` manualmente en el navegador |
| Falla al compilar un paquete | Falta compilador | `pkg install -y clang rust binutils` y repite el Paso 4 |

En las tres plataformas, el panel queda disponible en **http://127.0.0.1:5000**.

---

## Estructura del proyecto

```
Pandora/
├── server.py               Servidor Flask: endpoints REST y motor de streaming SSE
├── core.py                 Lógica base de HackingTool y colecciones
├── hackingtool.py          Catálogo y definiciones de las 200+ herramientas
├── os_detect.py            Detección de OS, Termux y gestores de paquetes
├── start_dashboard.sh      Lanzador con verificación de entorno
├── requirements.txt        Dependencias de Python (Flask, Flask-CORS, Rich)
├── static/
│   ├── css/
│   │   └── style.css       Estilos: HUD tecnológico + diseño responsive móvil
│   └── js/
│       └── app.js          Controlador SPA, router por hash, buffer SSE y chat de IA
├── templates/
│   └── index.html          Estructura HTML5 de la SPA
├── images/
│   └── prime/              Capturas del panel de control
└── tools/                  Módulos por categoría (anonsurf, termux_support, ...)
```

---

## Pila tecnológica

| Capa | Tecnología |
| :--- | :--- |
| Backend | Python 3.10+, Flask, Flask-CORS, Server-Sent Events |
| Frontend | HTML5, CSS3 (glassmorphism + HUD), JavaScript (SPA, sin frameworks) |
| Transmisión | Server-Sent Events sobre `subprocess` con búfer atómico |
| Plataformas | Linux, Windows, Android (Termux) |
| Iconografía | Font Awesome |

---

## Aviso legal

> **Uso exclusivamente ético y autorizado.** Pandora Prime está destinado únicamente a investigación de seguridad, pruebas de penetración autorizadas y educación. Emplear esta plataforma contra sistemas o infraestructuras sin autorización previa y por escrito es ilegal. Los desarrolladores no asumen responsabilidad alguna por el uso indebido de este software.

---

<div align="center">

**Pandora Prime** — Suite de Ciberseguridad · 2026

<i>El conocimiento es poder, pero solo si se usa con un propósito.</i>

</div>
