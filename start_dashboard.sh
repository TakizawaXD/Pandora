#!/bin/bash
# ── PANDORA FRAMEWORK - WEB DASHBOARD LAUNCHER ──
# Mod by TAKIZAWA

echo "================================══════════════════════════════"
echo " PANDORA FRAMEWORK - WEB DASHBOARD LAUNCHER"
echo " Mod by TAKIZAWA"
echo "================================══════════════════════════════"

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

# Check Python version
python3 -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)"
if [ $? -ne 0 ]; then
    echo "[ERROR] Python 3.10 or newer is required."
    exit 1
fi

# Ensure requirements installed
python3 -c "import flask, flask_cors, rich" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "[INFO] Installing required packages..."
    python3 -m pip install -r requirements.txt flask flask-cors --break-system-packages 2>/dev/null || pip install -r requirements.txt flask flask-cors
fi

# Auto-update: mantiene Pandora Prime siempre actualizado al arrancar
if [ "${PANDORA_AUTO_UPDATE:-1}" != "0" ] && [ -d .git ]; then
    echo "[INFO] Buscando actualizaciones de Pandora Prime..."
    if git fetch --quiet origin 2>/dev/null; then
        if git pull --ff-only 2>/dev/null; then
            echo "[OK] Repositorio actualizado a la ultima version."
        else
            echo "[INFO] No se pudo hacer fast-forward (cambios locales). Continuando con la version actual."
        fi
    else
        echo "[INFO] Sin conexion o sin remoto. Continuando con la version actual."
    fi
fi

# Ensure port 5000 is free
fuser -k 5000/tcp 2>/dev/null || pkill -f "server.py" 2>/dev/null || true
sleep 0.5

echo "[SUCCESS] Dependencies verified!"
echo "[INFO] Starting Pandora Web Server at http://127.0.0.1:5000..."

# Open browser in background (handling Linux desktop & Termux)
(sleep 1.5 && (
    if command -v termux-open-url &>/dev/null; then
        termux-open-url http://127.0.0.1:5000
    elif command -v termux-open &>/dev/null; then
        termux-open http://127.0.0.1:5000
    elif command -v xdg-open &>/dev/null; then
        xdg-open http://127.0.0.1:5000 2>/dev/null
    else
        python3 -m webbrowser http://127.0.0.1:5000 2>/dev/null
    fi
)) &

# Launch Flask Server
python3 server.py
