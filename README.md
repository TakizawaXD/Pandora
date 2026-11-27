<div align="center">

# 🌌 PANDORA PRIME — v3.0.0 PANEL DE CONTROL & AI WAR ROOM
### 🛡 Suite de Ciberseguridad | Panel Web Tipo Aplicación

<p><b>Suite de Ciberseguridad Todo-en-Uno, War Room Multi-Agente de IA y Espacios de Trabajo Interactivos por Herramienta</b></p>

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Backend-Flask_SSE-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![JS SPA](https://img.shields.io/badge/Frontend-Vanilla_JS_SPA-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/)
[![Responsive](https://img.shields.io/badge/UI-Responsive_Mobile_App-00f3ff?style=for-the-badge)](#)
[![AI Agency](https://img.shields.io/badge/AI-5_Specialized_Personas-ff007f?style=for-the-badge)](#)

---

**PANDORA PRIME** es una plataforma integral de ciberseguridad, pentesting y respuesta a incidentes rediseñada sobre la base de `hackingtool`. La edición **v3.0.0 Prime** moderniza por completo el frontend: **todo funciona con botones** (sin escribir comandos a mano), una **estética tecnológica tipo HUD**, un **modal de consola** para la salida de ejecución en vivo, **instalación por herramienta** y un **rediseño responsive que funciona como una aplicación móvil** (menú lateral deslizante + barra de navegación inferior). Mantiene el **Asistente de IA con 5 Personas**, el **War Room Multi-Agente** y el **Streaming SSE en Tiempo Real**.

</div>

---

## 📸 Capturas

<div align="center">

### 🖥️ Panel de Control (Escritorio)
<img src="images/prime/dashboard.jpg" alt="Pandora Prime — Dashboard" width="90%">

### 🧰 Página Dedicada por Herramienta · Opciones con Botones
<img src="images/prime/tool-page.jpg" alt="Pandora Prime — Página de herramienta" width="90%">

### 🖳 Modal de Consola · Salida de Ejecución en Vivo (SSE)
<img src="images/prime/console.jpg" alt="Pandora Prime — Consola de ejecución" width="90%">

### 📱 Aplicación Móvil · Barra Inferior + Menú Lateral
<img src="images/prime/mobile.jpg" alt="Pandora Prime — Vista móvil" width="300">

</div>

---

## ⚡ Inicio Rápido (cualquier sistema operativo)

```bash
# 1. Clona el repositorio
git clone https://github.com/TakizawaXD/Pandora.git
cd Pandora

# 2. Instala las dependencias de Python
pip install -r requirements.txt

# 3. Arranca el panel
python server.py
```

Luego abre en tu navegador: **http://127.0.0.1:5000**

> En Windows, si `git clone` falla por rutas largas, usa una carpeta corta (p. ej. `C:\Pandora`) o ejecuta antes `git config --global core.longpaths true`.

---

## 🏗️ Arquitectura General del Sistema

El framework opera mediante una arquitectura desacoplada de alto rendimiento basada en cliente-servidor:

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                PANDORA WEB DASHBOARD (SPA)                              │
│                                                                                         │
│  ┌─────────────────────────┐   ┌───────────────────────────┐   ┌─────────────────────┐  │
│  │   Grid & Categorías     │   │ Página por Herramienta    │   │  War Room & AI Chat │  │
│  │ (Filtros/Búsqueda '/')  │   │  (#tool/<tool_id>)        │   │ (5 Personas IA)     │  │
│  └────────────┬────────────┘   └─────────────┬─────────────┘   └──────────┬──────────┘  │
└───────────────┼──────────────────────────────┼────────────────────────────┼─────────────┘
                │                              │                            │
                │        HTTP REST / EventSource (Server-Sent Events)       │
                ▼                              ▼                            ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              PANDORA FLASK BACKEND ENGINE                               │
│                                                                                         │
│  ┌─────────────────────────┐   ┌───────────────────────────┐   ┌─────────────────────┐  │
│  │    server.py Engine     │   │     os_detect.py OS       │   │  huggingface_ai.py  │  │
│  │ (SSE Stream & Process)  │   │  (Linux / Termux / Root)  │   │ (5 Personas + Local)│  │
│  └────────────┬────────────┘   └─────────────┬─────────────┘   └──────────┬──────────┘  │
└───────────────┼──────────────────────────────┼────────────────────────────┼─────────────┘
                │                              │                            │
                ▼                              ▼                            ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              SISTEMA OPERATIVO / TOOLKIT                                │
│                                                                                         │
│     [Nmap] [Sqlmap] [Anonsurf] [Hydra] [Metasploit] [Sublist3r] [Termux PRoot/TUR]      │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 🔥 Novedades y Componentes de esta Actualización (v2.0.0)

### 1. 🌐 Página Dedicada y Menú Ejecutable Propio por Herramienta (`#tool/<tool_id>`)
Cada una de las más de 200+ herramientas del framework cuenta ahora con su **propia página y menú interactivo exclusivo**:
- **Router SPA por Hash**: Permite navegar entre la vista principal de grid y la página dedicada de cualquier herramienta (`#tool/tool_1_anonymously_surf`) sin recargar la página.
- **Menú de Acciones de Herramienta**:
  1. `▶ 1. Ejecutar / Configurar`: Acceso inmediato al panel de parámetros.
  2. `📦 2. Instalar Herramienta`: Clonación de repositorio e instalación de dependencias en vivo.
  3. `🔄 3. Actualizar Repositorio`: Actualización de código vía `git pull`.
  4. `🌐 4. Documentación Oficial`: Enlace al repositorio original upstream.
- **Banco de Trabajo & Editor de Parámetros**:
  - **Campo de Objetivo (Target IP/URL/Host)**: Pre-llenado y sincronizado globalmente.
  - **Presets Tácticos**: `Estándar`, `Agresivo (-A -T4)`, `Sigiloso (-sS -T2)` y `Manual`.
  - **Generador de Comando Bash en Tiempo Real**: Visualización interactiva del comando exacto a ejecutar según los parámetros ajustados.
  - **Terminal Embebida**: Consola dedicada en la página de la herramienta para ver los resultados en vivo.

### 2. ⚡ Motor de Streaming de Salida SSE (`server.py` & `app.js`)
- **Server-Sent Events (SSE)**: Transmisión en directo del stdout y stderr de los subprocesos línea por línea hacia el navegador.
- **Búfer de Red Atómico (`app.js`)**: Solución completa para fragmentación de paquetes TCP/HTTP, garantizando que el streaming no pierda datos ni falle con fragmentos parciales.
- **Sanitización de Privilegios**: Detección inteligente de entornos Root/Termux para omitir prefijos `sudo` redundantes cuando no existen en el sistema.

### 3. 🧠 Escuadrón de IA de 5 Personas Especializadas
La inteligencia de asistencia en ciberseguridad se divide en 5 agentes con roles tácticos definidos:
- **🥷 Takizawa (Comandante & Chief Specialist)**: Estrategia global de pentesting, coordinación y liderazgo de misión.
- **👻 Ghost (Reconocimiento Sigiloso & Evasión AV)**: Bypass de WAF/EDR, escaneo pasivo y maniobras encubiertas.
- **🛡️ Aegis (Defensor & Respuesta a Incidentes)**: Hardening de servidores, análisis forense y mitigación de amenazas.
- **🔍 Cipher (Auditor de Código & Criptografía)**: Análisis estático de código (SAST), detección de SQLi, XSS y fallos criptográficos.
- **⚡ Spectre (Explotación & Payloads)**: Desarrollo de exploits, escalada de privilegios y ataques post-explotación.

### 4. 🏢 War Room Multi-Agente
- Panel de control interactivo que permite ingresar un objetivo (IP o Dominio) y desplegar simultáneamente a las 5 personas de IA para generar un **Informe Multi-Agente Coordinado** con recomendaciones de comandos ejecutables directamente en la terminal con un clic.

### 5. 📱 Soporte Nativo para Termux (Android No-Root)
- Detección automática del entorno Android (`$PREFIX`, `/data/data/com.termux`).
- Suite de configuración No-Root mediante **PRoot (Kali Linux / Ubuntu)**.
- Instalación de entorno gráfico **GUI (XFCE4 + VNC Server)**.
- Integración con repositorios nativos **TUR (Termux User Repository)**.

---

## 📡 Documentación de la API REST / SSE

El servidor backend expone los siguientes endpoints HTTP/JSON y streaming:

| Método | Endpoint | Descripción |
| :--- | :--- | :--- |
| `GET` | `/api/system` | Información de hardware, OS, CPU, RAM y estado de Egresado/Proxy IP. |
| `GET` | `/api/categories` | Lista de categorías de herramientas con contadores de instalación. |
| `GET` | `/api/tools` | Lista completa de herramientas con filtros de búsqueda y estado. |
| `GET` | `/api/tools/<tool_id>` | Detalles completos y configuración de una herramienta específica. |
| `POST` | `/api/tools/<tool_id>/run` | **SSE Stream**: Ejecuta la herramienta recibiendo `{ "args": "..." }`. |
| `POST` | `/api/tools/<tool_id>/install` | **SSE Stream**: Ejecuta los comandos de instalación de la herramienta. |
| `POST` | `/api/tools/<tool_id>/update` | **SSE Stream**: Ejecuta la actualización `git pull` de la herramienta. |
| `POST` | `/api/exec` | **SSE Stream**: Ejecuta cualquier comando bash introducido en la terminal. |
| `POST` | `/api/ai/chat` | Consulta a una persona específica de la IA de Pandora. |
| `POST` | `/api/ai/agency-briefing` | Genera un informe multi-agente de las 5 personas para el War Room. |

---

## 🚀 Guía de Instalación y Despliegue

### 🖥️ 1. En Linux (Kali Linux, Ubuntu, Debian, Parrot)

```bash
# 1. Clonar el repositorio
git clone https://github.com/TakizawaXD/Pandora.git
cd Pandora

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Iniciar el Web Dashboard
bash start_dashboard.sh
```

Abre en tu navegador: `http://127.0.0.1:5000`

---

### 📱 2. En Termux (Android - Sin necesidad de Root)

> **Recomendación:** Utiliza Termux instalado desde [F-Droid](https://f-droid.org/es/packages/com.termux/).

```bash
# 1. Actualizar paquetes del sistema
pkg update && pkg upgrade -y
pkg install python git curl wget -y

# 2. Clonar repositorio
git clone https://github.com/TakizawaXD/Pandora.git
cd Pandora

# 3. Instalar requerimientos y lanzar dashboard
pip install -r requirements.txt
bash start_dashboard.sh
```

---

## 🗂️ Estructura del Proyecto

```
Pandora/
├── server.py               # Servidor Flask principal, Endpoints REST y Motor SSE Stream
├── core.py                 # Lógica base de HackingTool y colecciones CLI
├── hackingtool.py          # Definiciones y catálogo de más de 200+ herramientas
├── os_detect.py            # Módulo de detección de OS, Termux y administradores de paquetes
├── start_dashboard.sh      # Launcher bash con verificación automática de entorno
├── requirements.txt        # Dependencias de Python (Flask, Flask-CORS, requests, etc.)
├── static/
│   ├── css/
│   │   └── style.css       # Estilos CSS Cyberpunk Dark Glassmorphism
│   └── js/
│       └── app.js          # Controlador SPA, Router por Hash, SSE Stream Buffer y AI Chat
├── templates/
│   └── index.html          # Estructura HTML5 de la aplicación SPA
└── tools/                  # Módulos y scripts individuales por categoría
    ├── anonsurf.py
    ├── termux_support.py
    └── ...
```

---

## ⚖️ Aviso Legal / Disclaimer

> **USO EXCLUSIVAMENTE ÉTICO Y AUTORIZADO.** Pandora Framework está diseñado únicamente para investigaciones de seguridad, pruebas de penetración autorizadas y educación. El uso de esta plataforma contra infraestructuras sin autorización previa es ilegal. El desarrollador no asume responsabilidad alguna por el uso indebido de este software.

---

<div align="center">
<b>Takizawa Mod — 2026</b><br>
<i>"El conocimiento es poder, pero solo si se usa con un propósito."</i>
</div>