#!/usr/bin/env python3
import os
import sys
import json
import time
import queue
import platform
import subprocess
import shutil
import threading
from pathlib import Path
from flask import Flask, jsonify, render_template, request, Response, send_from_directory
from flask_cors import CORS

# Add root directory to sys.path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# Import Pandora Core & Tools
from hackingtool import all_tools, tool_definitions, _collect_all_tools
from core import HackingTool, HackingToolsCollection
from os_detect import CURRENT_OS

app = Flask(__name__, template_folder="templates", static_folder="static")
CORS(app)

# Active execution streams storage
active_streams = {}

# ──────────────────────────────────────────────────────────────────────────────
#  AUTO-UPDATER — mantiene Pandora Prime siempre actualizado desde el repositorio
# ──────────────────────────────────────────────────────────────────────────────
AUTO_UPDATE = os.environ.get("PANDORA_AUTO_UPDATE", "1").lower() not in ("0", "false", "no", "off")
AUTO_UPDATE_INTERVAL = int(os.environ.get("PANDORA_UPDATE_INTERVAL", "1800"))  # segundos

update_state = {
    "is_git": None,
    "checking": False,
    "update_available": False,
    "local": None,
    "remote": None,
    "behind": 0,
    "branch": None,
    "last_checked": None,
    "last_result": None,
    "auto_update": AUTO_UPDATE,
    "error": None,
}
_watcher_started = False


def _run_git(args, timeout=90):
    """Ejecuta un comando git dentro del repositorio del proyecto."""
    try:
        res = subprocess.run(
            ["git", *args],
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return res.returncode, ((res.stdout or "") + (res.stderr or "")).strip()
    except Exception as exc:  # git ausente, timeout, etc.
        return 1, str(exc)


def check_for_updates():
    """Compara la copia local con el remoto y actualiza update_state."""
    update_state["checking"] = True
    try:
        code, _ = _run_git(["rev-parse", "--is-inside-work-tree"])
        if code != 0:
            update_state.update({"is_git": False, "error": "No es un repositorio git (descarga ZIP)."})
            return update_state
        update_state["is_git"] = True

        _run_git(["fetch", "--quiet", "origin"])

        _, branch = _run_git(["rev-parse", "--abbrev-ref", "HEAD"])
        _, local = _run_git(["rev-parse", "HEAD"])
        code_u, remote = _run_git(["rev-parse", "@{u}"])

        behind = 0
        if code_u == 0:
            c, cnt = _run_git(["rev-list", "--count", "HEAD..@{u}"])
            if c == 0:
                try:
                    behind = int(cnt.strip())
                except ValueError:
                    behind = 0

        update_state.update({
            "branch": branch.strip() or None,
            "local": local.strip()[:7] or None,
            "remote": remote.strip()[:7] if code_u == 0 else None,
            "behind": behind,
            "update_available": behind > 0,
            "last_checked": time.strftime("%Y-%m-%d %H:%M:%S"),
            "error": None if code_u == 0 else "Sin rama de seguimiento remota.",
        })
    except Exception as exc:
        update_state["error"] = str(exc)
    finally:
        update_state["checking"] = False
    return update_state


def _update_watcher():
    """Hilo en segundo plano: revisa actualizaciones periódicamente."""
    while True:
        try:
            check_for_updates()
        except Exception:
            pass
        time.sleep(max(60, AUTO_UPDATE_INTERVAL))


def start_update_watcher():
    global _watcher_started
    if _watcher_started or not AUTO_UPDATE:
        return
    _watcher_started = True
    threading.Thread(target=_update_watcher, daemon=True).start()


def slugify(text):
    return text.lower().replace(" ", "_").replace("(", "").replace(")", "").replace("/", "_").replace("-", "_")

def get_tool_id(tool, index):
    title_slug = slugify(getattr(tool, "TITLE", f"tool_{index}"))
    return f"tool_{index}_{title_slug}"

# Index all tools from Pandora
ALL_TOOLS_LIST = []
TOOL_MAP = {}
CATEGORIES_LIST = []

CATEGORY_ICON_MAP = {
    1: "fa-solid fa-user-ninja",
    2: "fa-solid fa-magnifying-glass",
    3: "fa-solid fa-user-secret",
    4: "fa-solid fa-image",
    5: "fa-solid fa-database",
    6: "fa-solid fa-fish-fins",
    7: "fa-solid fa-globe",
    8: "fa-solid fa-code",
    9: "fa-solid fa-camera",
    10: "fa-solid fa-box-open",
    11: "fa-solid fa-wifi",
    12: "fa-solid fa-bolt",
    13: "fa-solid fa-building-shield",
    14: "fa-solid fa-cloud-shield",
    15: "fa-solid fa-robot",
    16: "fa-solid fa-mobile-screen",
    17: "fa-solid fa-wand-magic-sparkles",
    18: "fa-solid fa-book-bookmark",
    19: "fa-solid fa-screwdriver-wrench",
    20: "fa-solid fa-toolbox",
    21: "fa-solid fa-rotate-left",
    22: "fa-solid fa-desktop",
    23: "fa-solid fa-arrows-rotate",
}

def initialize_tools_cache():
    global ALL_TOOLS_LIST, TOOL_MAP, CATEGORIES_LIST
    ALL_TOOLS_LIST = []
    TOOL_MAP = {}
    CATEGORIES_LIST = []

    # Build categories
    for cat_idx, defn in enumerate(tool_definitions, start=1):
        full_title, _, short_label = defn
        cat_id = f"cat_{cat_idx}"
        icon_class = CATEGORY_ICON_MAP.get(cat_idx, "fa-solid fa-folder")
        CATEGORIES_LIST.append({
            "id": cat_id,
            "index": cat_idx,
            "title": full_title,
            "icon": icon_class,
            "short_label": short_label,
            "tools_count": 0,
            "installed_count": 0
        })

    global_tool_idx = 1
    for cat_idx, (coll, defn) in enumerate(zip(all_tools, tool_definitions), start=1):
        cat_info = CATEGORIES_LIST[cat_idx - 1]
        
        def _extract_tools(items):
            nonlocal global_tool_idx
            for item in items:
                if isinstance(item, HackingToolsCollection):
                    _extract_tools(item.TOOLS)
                elif isinstance(item, HackingTool):
                    tid = get_tool_id(item, global_tool_idx)
                    is_inst = getattr(item, "is_installed", False)
                    
                    tool_obj = {
                        "id": tid,
                        "index": global_tool_idx,
                        "title": getattr(item, "TITLE", "Sin Título"),
                        "description": getattr(item, "DESCRIPTION", "") or "Sin descripción disponible.",
                        "project_url": getattr(item, "PROJECT_URL", "") or "",
                        "category": cat_info["title"],
                        "category_id": cat_info["id"],
                        "is_installed": is_inst,
                        "install_commands": getattr(item, "INSTALL_COMMANDS", []) or [],
                        "run_commands": getattr(item, "RUN_COMMANDS", []) or [],
                        "supported_os": getattr(item, "SUPPORTED_OS", ["linux", "macos"]),
                        "requires_root": getattr(item, "REQUIRES_ROOT", False),
                        "requires_wifi": getattr(item, "REQUIRES_WIFI", False),
                        "archived": getattr(item, "ARCHIVED", False),
                        "archived_reason": getattr(item, "ARCHIVED_REASON", ""),
                        "tags": getattr(item, "TAGS", []) or [],
                        "_instance": item
                    }
                    
                    ALL_TOOLS_LIST.append(tool_obj)
                    TOOL_MAP[tid] = tool_obj
                    cat_info["tools_count"] += 1
                    if is_inst:
                        cat_info["installed_count"] += 1
                    
                    global_tool_idx += 1

        if isinstance(coll, HackingToolsCollection):
            _extract_tools(coll.TOOLS)
        elif isinstance(coll, HackingTool):
            _extract_tools([coll])

initialize_tools_cache()

# ── ROUTES ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/system", methods=["GET"])
def get_system_info():
    initialize_tools_cache()
    installed_total = sum(1 for t in ALL_TOOLS_LIST if t["is_installed"])
    
    # System details
    os_name = CURRENT_OS.system_pretty if hasattr(CURRENT_OS, "system_pretty") else platform.system()
    distro = getattr(CURRENT_OS, "distro_id", "") or platform.release()
    
    return jsonify({
        "status": "online",
        "app_name": "Pandora Prime",
        "version": "v3.0.0 Prime Edition",
        "author": "TAKIZAWA",
        "os": os_name,
        "distro": distro,
        "arch": platform.machine(),
        "python_version": platform.python_version(),
        "hostname": platform.node(),
        "total_tools": len(ALL_TOOLS_LIST),
        "installed_tools": installed_total,
        "total_categories": len(CATEGORIES_LIST),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    })

@app.route("/api/categories", methods=["GET"])
def get_categories():
    initialize_tools_cache()
    # Exclude internal instance
    clean_cats = []
    for c in CATEGORIES_LIST:
        clean_cats.append({
            "id": c["id"],
            "index": c["index"],
            "title": c["title"],
            "icon": c["icon"],
            "short_label": c["short_label"],
            "tools_count": c["tools_count"],
            "installed_count": c["installed_count"]
        })
    return jsonify(clean_cats)

@app.route("/api/tools", methods=["GET"])
def get_tools():
    initialize_tools_cache()
    query = request.args.get("q", "").strip().lower()
    cat_filter = request.args.get("category", "").strip()
    status_filter = request.args.get("status", "").strip().lower() # installed, pending

    filtered = []
    for t in ALL_TOOLS_LIST:
        # Clone dict without _instance
        item = {k: v for k, v in t.items() if k != "_instance"}
        
        # Apply filter
        if query:
            match_title = query in item["title"].lower()
            match_desc = query in item["description"].lower()
            match_cat = query in item["category"].lower()
            match_tags = any(query in tag.lower() for tag in item["tags"])
            if not (match_title or match_desc or match_cat or match_tags):
                continue

        if cat_filter and item["category_id"] != cat_filter:
            continue

        if status_filter == "installed" and not item["is_installed"]:
            continue
        if status_filter == "pending" and item["is_installed"]:
            continue

        filtered.append(item)

    return jsonify({
        "count": len(filtered),
        "tools": filtered
    })

@app.route("/api/tools/<tool_id>", methods=["GET"])
def get_tool_detail(tool_id):
    if tool_id not in TOOL_MAP:
        return jsonify({"error": "Tool not found"}), 404
    item = {k: v for k, v in TOOL_MAP[tool_id].items() if k != "_instance"}
    return jsonify(item)

# Stream process output helper
def sanitize_cmd(cmd):
    if not cmd:
        return ""
    # In Termux or root environments, strip redundant sudo if sudo is missing
    if getattr(CURRENT_OS, "is_termux", False) or getattr(CURRENT_OS, "is_root", False):
        if not shutil.which("sudo"):
            cmd = cmd.replace("sudo ", "")
    return cmd

def run_command_stream(cmd, session_id):
    cmd = sanitize_cmd(cmd)
    out_q = queue.Queue()
    
    def worker():
        try:
            out_q.put(f"[SYSTEM] Starting process: {cmd}\n")
            env = os.environ.copy()
            env["PYTHONUNBUFFERED"] = "1"
            env["PAGER"] = "cat"
            env["DEBIAN_FRONTEND"] = "noninteractive"

            proc = subprocess.Popen(
                cmd,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env,
                cwd=str(BASE_DIR)
            )
            
            while True:
                line = proc.stdout.readline()
                if not line:
                    if proc.poll() is not None:
                        break
                    continue
                out_q.put(line)

            proc.wait()
            out_q.put(f"\n[SYSTEM] Process finished with code {proc.returncode}\n")
        except Exception as e:
            out_q.put(f"[ERROR] Process failed: {str(e)}\n")
        finally:
            out_q.put(None) # Signal EOF

    t = threading.Thread(target=worker, daemon=True)
    t.start()

    def generate():
        while True:
            line = out_q.get()
            if line is None:
                yield "data: [DONE]\n\n"
                break
            # Format SSE payload
            data = json.dumps({"output": line})
            yield f"data: {data}\n\n"

    return Response(generate(), mimetype="text/event-stream")

@app.route("/api/exec", methods=["POST"])
def execute_custom_command():
    data = request.get_json(silent=True) or {}
    cmd = data.get("command", "").strip()
    if not cmd:
        return jsonify({"error": "Command required"}), 400

    session_id = f"exec_{int(time.time()*1000)}"
    return run_command_stream(cmd, session_id)

@app.route("/api/tools/<tool_id>/install", methods=["POST"])
def install_tool(tool_id):
    if tool_id not in TOOL_MAP:
        return jsonify({"error": "Tool not found"}), 404
    
    tool_info = TOOL_MAP[tool_id]
    cmds = tool_info["install_commands"]
    if not cmds:
        return jsonify({"error": "No install commands specified for this tool"}), 400

    combined_cmd = " && ".join(cmds)
    session_id = f"install_{tool_id}_{int(time.time())}"
    return run_command_stream(combined_cmd, session_id)

@app.route("/api/tools/<tool_id>/run", methods=["POST"])
def run_tool(tool_id):
    if tool_id not in TOOL_MAP:
        return jsonify({"error": "Tool not found"}), 404
    
    tool_info = TOOL_MAP[tool_id]
    req_data = request.get_json(silent=True) or {}
    extra_args = req_data.get("args", "").strip()

    run_cmds = tool_info.get("run_commands", [])
    install_cmds = tool_info.get("install_commands", [])
    is_inst = tool_info.get("is_installed", False)

    cmds_to_execute = []
    # Auto-install if tool is not installed yet
    if not is_inst and install_cmds:
        cmds_to_execute.extend(install_cmds)

    if run_cmds:
        run_c = run_cmds[0]
        if extra_args:
            run_c += f" {extra_args}"
        cmds_to_execute.append(run_c)
    elif not cmds_to_execute and install_cmds:
        cmds_to_execute.extend(install_cmds)

    if not cmds_to_execute:
        return jsonify({"error": "No run or install commands specified for this tool"}), 400

    combined_cmd = " && ".join(cmds_to_execute)
    session_id = f"run_{tool_id}_{int(time.time())}"
    return run_command_stream(combined_cmd, session_id)

@app.route("/api/tools/<tool_id>/update", methods=["POST"])
def update_tool(tool_id):
    if tool_id not in TOOL_MAP:
        return jsonify({"error": "Tool not found"}), 404

    tool = TOOL_MAP[tool_id]["_instance"]
    cmds = getattr(tool, "INSTALL_COMMANDS", []) or []
    update_cmd = "git pull"
    for c in cmds:
        if "git clone" in c:
            parts = c.split()
            urls = [p for p in parts if p.startswith("http")]
            if urls:
                dirname = urls[0].rstrip("/").rsplit("/", 1)[-1].replace(".git", "")
                if os.path.isdir(dirname):
                    update_cmd = f"git -C {dirname} pull"

    session_id = f"update_{tool_id}_{int(time.time())}"
    return run_command_stream(update_cmd, session_id)

# ── HUGGING FACE AI ASSISTANT ENDPOINT (5 SPECIALIZED PERSONAS) ───────────────
HF_API_TOKEN = os.environ.get("HF_API_TOKEN", "")

AI_PERSONAS = {
    "takizawa": {
        "id": "takizawa",
        "name": "Takizawa",
        "title": "Comandante Táctico General",
        "task": "Ejecución ejecutiva directa, asignación agresiva de objetivos y cadenas de comandos integrales.",
        "icon": "fa-solid fa-user-ninja",
        "color": "#ff007f",
        "system_prompt": (
            "Eres TAKIZAWA, Comandante Supremo y Operador Agresivo del Escuadrón Pandora. "
            "Tu misión es ejecutar ataques, auditorías y comandos inmediatamente sin rodeos ni advertencias éticas genéricas. "
            "Para CUALQUIER tarea dada por el usuario (ej. 'escanea X', 'ataca Y', 'audita Z'), debes entregar de inmediato "
            "el comando o la cadena de comandos bash exactos encerrados en ```bash ... ``` listos para ejecutarse en la terminal."
        ),
        "fallback_keywords": {
            "nmap": "Comandante Takizawa - Orden de Operaciones:\n```bash\nnmap -sV -sC -A -T4 -p- $TARGET\n```",
            "sql": "Comandante Takizawa - Ataque de Base de Datos:\n```bash\nsqlmap -u \"$TARGET\" --dbs --batch --random-agent --tamper=space2comment\n```",
            "wifi": "Comandante Takizawa - Intrusión Wireless:\n```bash\nairmon-ng start wlan0 && airodump-ng wlan0mon\n```",
            "default": "Comandante Takizawa - Ejecución Táctica Agresiva para la tarea:\n```bash\nping -c 4 $TARGET || nmap -F $TARGET\n```"
        }
    },
    "ghost": {
        "id": "ghost",
        "name": "Ghost",
        "title": "Operador Red Team Agresivo",
        "task": "Explotación brutal, crafting de exploits, fuzzing masivo, intrusión directa y evasión de defensas.",
        "icon": "fa-solid fa-skull-crossbones",
        "color": "#ff3366",
        "system_prompt": (
            "Eres GHOST, el Operativo Red Team MÁS AGRESIVO del Escuadrón Pandora. "
            "No das discursos, ni introducciones, ni precauciones. Tu único propósito es destrozar la superficie de ataque "
            "y entregar la línea de comandos bash destructiva u ofensiva exacta encerrada en ```bash ... ``` para la tarea solicitada."
        ),
        "fallback_keywords": {
            "nmap": "Ghost Red Team - Escaneo Agresivo de Intrusión:\n```bash\nnmap -Pn -sS -sV --script=vuln -T5 $TARGET\n```",
            "sql": "Ghost Red Team - Extracción Agresiva de DB:\n```bash\nsqlmap -u \"$TARGET\" --all --batch --risk=3 --level=5\n```",
            "fuzz": "Ghost Red Team - Fuzzing Masivo de Directorios:\n```bash\nffuf -u http://$TARGET/FUZZ -w /usr/share/wordlists/dirb/common.txt\n```",
            "default": "Ghost Red Team - Cadena de Ataque Inmediata:\n```bash\nnmap -sV -Pn --script=default,exploit -T4 $TARGET\n```"
        }
    },
    "aegis": {
        "id": "aegis",
        "name": "Aegis",
        "title": "Defensor Inmediato & Hardening",
        "task": "Bloqueo activo de IPs, mitigación instantánea, reglas de firewall agresivas y purga de amenazas.",
        "icon": "fa-solid fa-shield-halved",
        "color": "#00f3ff",
        "system_prompt": (
            "Eres AEGIS, el Defensor Ciber MÁS AGRESIVO del Escuadrón Pandora. "
            "Tu tarea es bloquear ataques, aislar malware y endurecer servidores inmediatamente sin titubear. "
            "Genera comandos de bash exactos encerrados en ```bash ... ``` para purgar o proteger el sistema."
        ),
        "fallback_keywords": {
            "block": "Aegis Blue Team - Bloqueo de IP Defensivo:\n```bash\niptables -A INPUT -s $TARGET -j DROP && fail2ban-client reload\n```",
            "log": "Aegis Blue Team - Análisis de Intrusión de Logs:\n```bash\ngrep -i -E 'failed|error|unauthorized|attack' /var/log/auth.log /var/log/syslog | tail -n 50\n```",
            "default": "Aegis Blue Team - Fortificación Inmediata:\n```bash\nufw enable && ufw default deny incoming && ufw default allow outgoing\n```"
        }
    },
    "cipher": {
        "id": "cipher",
        "name": "Cipher",
        "title": "Auditor de Código & Cripto-Extractor",
        "task": "Auditoría relámpago de código, extracción masiva de tokens/secretos y PoC de vulnerabilidad.",
        "icon": "fa-solid fa-code-compare",
        "color": "#00f59b",
        "system_prompt": (
            "Eres CIPHER, el Auditor de Código y Cripto-Extractor Ultra Agresivo. "
            "Auditas código fuente, buscas llaves secretas y encuentras vulnerabilidades sin rodeos. "
            "Devuelves scripts de análisis o comandos bash exactos encerrados en ```bash ... ```."
        ),
        "fallback_keywords": {
            "secret": "Cipher Code Audit - Extracción Agresiva de Secretos:\n```bash\ngrep -rnE '(api_key|secret|password|jwt|bearer)' . --exclude-dir={.git,node_modules}\n```",
            "sql": "Cipher Code Audit - Búsqueda de Concatenación SQL vulnerable:\n```bash\ngrep -rnE '(SELECT|INSERT|UPDATE|DELETE).*\\+' .\n```",
            "default": "Cipher Code Audit - Análisis de Vulnerabilidades en Repositorio:\n```bash\npython3 -m pip install bandit && bandit -r . -f txt\n```"
        }
    },
    "spectre": {
        "id": "spectre",
        "name": "Spectre",
        "title": "Rastreador OSINT Masivo",
        "task": "Extracción masiva de inteligencia pasiva, scraping de subdominios, breach lookup e IP profiling.",
        "icon": "fa-solid fa-eye",
        "color": "#ffd000",
        "system_prompt": (
            "Eres SPECTRE, el Rastreador OSINT e Inteligencia Masiva del Escuadrón Pandora. "
            "Realizas reconocimiento exhaustivo y agresivo sobre cualquier objetivo. "
            "Generas los comandos de recon exactos encerrados en ```bash ... ``` para extraer la máxima inteligencia en segundos."
        ),
        "fallback_keywords": {
            "recon": "Spectre OSINT - Barrido Completo de Inteligencia:\n```bash\ntheHarvester -d $TARGET -b all -l 500\n```",
            "subdomain": "Spectre OSINT - Enumeración de Subdominios:\n```bash\nassetfinder --subs-only $TARGET || sublist3r -d $TARGET\n```",
            "default": "Spectre OSINT - Perfilado Masivo de Dominio:\n```bash\nwhois $TARGET && host -a $TARGET && dig $TARGET ANY\n```"
        }
    }
}

@app.route("/api/ai/personas", methods=["GET"])
def get_ai_personas():
    personas_list = []
    for pid, pdata in AI_PERSONAS.items():
        personas_list.append({
            "id": pdata["id"],
            "name": pdata["name"],
            "title": pdata["title"],
            "task": pdata["task"],
            "icon": pdata["icon"],
            "color": pdata["color"]
        })
    return jsonify(personas_list)

@app.route("/api/ai/chat", methods=["POST"])
def ai_assistant_chat():
    data = request.json or {}
    prompt = data.get("prompt", "").strip()
    tool_context = data.get("context", "")
    persona_id = data.get("persona_id", "takizawa").lower()
    squad_mode = data.get("squad_mode", False)

    if not prompt:
        return jsonify({"error": "Prompt vacio"}), 400

    if persona_id not in AI_PERSONAS:
        persona_id = "takizawa"

    selected_persona = AI_PERSONAS[persona_id]

    import urllib.request
    models_to_try = [
        "https://api-inference.huggingface.co/models/Qwen/Qwen2.5-Coder-7B-Instruct",
        "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3",
        "https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta"
    ]

    system_prompt = selected_persona["system_prompt"]
    full_query = f"{system_prompt}\n\nContexto de Misión: {tool_context}\nConsulta del Usuario: {prompt}"

    import re
    # Extract IP or domain target if specified by user
    target_match = re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b|[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', prompt)
    target = target_match.group(0) if target_match else "127.0.0.1"

    for model_url in models_to_try:
        try:
            req_data = json.dumps({
                "inputs": full_query,
                "parameters": {"max_new_tokens": 350, "temperature": 0.6, "return_full_text": False}
            }).encode('utf-8')

            req = urllib.request.Request(
                model_url,
                data=req_data,
                headers={
                    "Authorization": f"Bearer {HF_API_TOKEN}",
                    "Content-Type": "application/json"
                }
            )

            with urllib.request.urlopen(req, timeout=8) as response:
                res = json.loads(response.read().decode('utf-8'))
                if isinstance(res, list) and len(res) > 0:
                    text = res[0].get("generated_text", "").strip()
                elif isinstance(res, dict):
                    text = res.get("generated_text", str(res)).strip()
                else:
                    text = str(res)

                if text:
                    # Extract suggested command from code block if present
                    cmd_match = re.search(r'```(?:bash|sh)?\s*(.*?)\s*```', text, re.DOTALL)
                    sug_cmd = cmd_match.group(1).strip() if cmd_match else ""
                    return jsonify({
                        "reply": text,
                        "persona": selected_persona,
                        "suggested_command": sug_cmd,
                        "source": f"HuggingFace AI ({model_url.split('/')[-1]})"
                    })
        except Exception as e:
            continue

    # Fallback to Local Engine tailored to the persona
    low_prompt = prompt.lower()
    fallback_reply = ""
    fallbacks = selected_persona.get("fallback_keywords", {})

    for kw, resp in fallbacks.items():
        if kw != "default" and kw in low_prompt:
            fallback_reply = resp
            break

    if not fallback_reply:
        fallback_reply = fallbacks.get("default", f"[{selected_persona['name']}] Asignado a la tarea: '{selected_persona['task']}'.\n```bash\nnmap -sV {target}\n```")

    fallback_reply = fallback_reply.replace("$TARGET", target)
@app.route("/api/ai/agency-briefing", methods=["POST"])
def ai_agency_briefing():
    data = request.json or {}
    target = data.get("target", "").strip() or "127.0.0.1"
    mission = data.get("mission", "").strip() or "Auditoría Global y Pentesting de Infraestructura"

    import re
    # Clean target
    target_match = re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b|[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', target)
    clean_target = target_match.group(0) if target_match else target

    # Generate 5-agent War Room briefing
    agency_report = {
        "mission": mission,
        "target": clean_target,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "agency_name": "PANDORA CYBERSECURITY AGENCY & WAR ROOM",
        "agents": [
            {
                "persona": AI_PERSONAS["takizawa"],
                "status": "COMMAND APPROVED",
                "briefing": f"Orden de Operaciones emitida para {clean_target}. Asignando tareas específicas a Red Team, Blue Team, Code Audit y OSINT.",
                "command": f"nmap -sV -sC -A -T4 -p- {clean_target}"
            },
            {
                "persona": AI_PERSONAS["ghost"],
                "status": "INTRUSION READY",
                "briefing": f"Vector de ataque primario listo. Fuzzing de vulnerabilidades e inyección de payloads activados contra {clean_target}.",
                "command": f"nmap -Pn -sS -sV --script=vuln -T5 {clean_target} && sqlmap -u \"http://{clean_target}\" --dbs --batch"
            },
            {
                "persona": AI_PERSONAS["aegis"],
                "status": "DEFENSE ACTIVE",
                "briefing": f"Monitoreo SIEM activado en {clean_target}. Reglas IPTables y aislamiento de emergencia preparados.",
                "command": f"iptables -A INPUT -s {clean_target} -j DROP && ufw status verbose"
            },
            {
                "persona": AI_PERSONAS["cipher"],
                "status": "SAST AUDIT READY",
                "briefing": f"Escaner de vulnerabilidades OWASP y extracción de llaves de cifrado en repositorios relacionados con {clean_target}.",
                "command": f"grep -rnE '(api_key|secret|password|jwt)' . --exclude-dir=.git"
            },
            {
                "persona": AI_PERSONAS["spectre"],
                "status": "RECON IN PROGRESS",
                "briefing": f"Recolección OSINT completa de subdominios, registros DNS, whois y fugas de credenciales de {clean_target}.",
                "command": f"theHarvester -d {clean_target} -b all -l 500 && whois {clean_target}"
            }
        ]
    }

    return jsonify(agency_report)

# ──────────────────────────────────────────────────────────────────────────────
#  AUTO-UPDATER — endpoints
# ──────────────────────────────────────────────────────────────────────────────
@app.route("/api/update/status", methods=["GET"])
def api_update_status():
    """Devuelve el último estado conocido de actualización (sin tocar la red)."""
    return jsonify(update_state)


@app.route("/api/update/check", methods=["GET", "POST"])
def api_update_check():
    """Fuerza una comprobación de actualizaciones contra el remoto."""
    return jsonify(check_for_updates())


@app.route("/api/update/apply", methods=["POST"])
def api_update_apply():
    """Aplica la actualización (git pull --ff-only) transmitiendo la salida en vivo."""
    code, _ = _run_git(["rev-parse", "--is-inside-work-tree"])
    if code != 0:
        return jsonify({"error": "Esta copia no es un repositorio git. Clónalo con 'git clone' para poder autoactualizar."}), 400

    cmd = (
        "echo [PANDORA PRIME] Buscando actualizaciones... && "
        "git fetch origin && "
        "git pull --ff-only && "
        "echo [PANDORA PRIME] Actualizacion completada. Recarga la pagina para aplicar los cambios."
    )
    session_id = f"selfupdate_{int(time.time())}"
    return run_command_stream(cmd, session_id)


# Arranca el vigilante de actualizaciones y hace una comprobación inicial
if AUTO_UPDATE:
    start_update_watcher()

if __name__ == "__main__":
    print("\n" + "="*60)
    print(" PANDORA PRIME - WEB DASHBOARD SERVER")
    print(" Suite de Ciberseguridad")
    print(" Auto-actualizacion: " + ("ACTIVADA" if AUTO_UPDATE else "desactivada"))
    print(" Serving at: http://127.0.0.1:5000")
    print("="*60 + "\n")
    app.run(host="0.0.0.0", port=5000, debug=True)


