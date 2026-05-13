<div align="center">

# 🌌 PANDORA FRAMEWORK
### 🛠 Mod by TAKIZAWA

<p><b>Advanced All-in-One Hacking Framework for Researchers & Pentesters</b></p>

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)&nbsp;
[![Version](https://img.shields.io/badge/PANDORA-v2.0.0-magenta?style=flat-square)](#)&nbsp;
[![Termux](https://img.shields.io/badge/Termux-Supported-orange?style=flat-square&logo=termux&logoColor=white)](#)&nbsp;
[![Takizawa](https://img.shields.io/badge/Mod_by-TAKIZAWA-yellow?style=flat-square)](#)

---

**PANDORA** es una versión optimizada y rediseñada del framework `hackingtool`. Cuenta con una interfaz tipo Dashboard profesional, búsqueda inteligente integrada y soporte nativo para entornos sin root en **Termux**.

</div>

---

## 🚀 Guía de Instalación

### 🖥️ 1. Instalación en PC (Linux / Kali / Ubuntu / Parrot)

Para usar Pandora en tu computadora, asegúrate de cumplir con los requisitos básicos.

**Requisitos:**
*   **OS:** Linux (Debian-based recomendado)
*   **Python:** 3.10 o superior
*   **Permisos:** Usuario con privilegios `sudo`
*   **Espacio:** ~500MB para herramientas base

**Pasos:**
```bash
# 1. Clonar el repositorio
git clone https://github.com/Z4nzu/hackingtool.git
cd hackingtool

# 2. Ejecutar el instalador automático
sudo python3 install.py

# 3. Lanzar Pandora
hackingtool
```

---

### 📱 2. Instalación en Teléfono (Android - Termux)

¡No necesitas ser usuario Root! Pandora está optimizado para funcionar en entornos **No-Root** usando PRoot.

**Requisitos:**
*   **App:** [Termux](https://f-droid.org/es/packages/com.termux/) (Descárgalo desde F-Droid para evitar errores de Google Play)
*   **Espacio:** ~1GB libre en memoria interna

**Pasos en la terminal de Termux:**
```bash
# 1. Actualizar repositorios y paquetes base
pkg update && pkg upgrade -y

# 2. Instalar dependencias necesarias
pkg install python git curl wget -y

# 3. Clonar el proyecto
git clone https://github.com/Z4nzu/hackingtool.git
cd hackingtool

# 4. Instalar librerías de Python
pip install -r requirements.txt

# 5. Ejecutar Pandora
python3 hackingtool.py
```

> [!TIP]
> **Para usuarios de Termux:** Una vez dentro de Pandora, ve a la opción **22 (Termux Setup)** para configurar Ubuntu dentro de tu móvil y poder usar herramientas que normalmente pedirían root.

---

## ⚡ Comandos Rápidos de Pandora

| Comando | Acción |
|:---:|---|
| `/buscar` | Escribe `/` seguido de una palabra (ej: `/nmap`) para filtrar herramientas al instante. |
| `q` o `exit` | Salir de Pandora desde cualquier menú. |
| `99` | Volver al menú anterior. |
| `97` | Instalar TODAS las herramientas de una categoría a la vez. |

---

## 🎨 Características de la Versión PANDORA

*   **Dashboard Inteligente**: Herramientas agrupadas por tipo de misión (Recon, Web, Redes, Termux).
*   **Responsive UI**: El menú se adapta si usas una pantalla de PC o la pantalla estrecha de un teléfono.
*   **Filtros Dinámicos**: Todas las categorías tienen su propio buscador interno.
*   **Estado Visual**: Sabrás qué herramientas están instaladas con etiquetas claras de `[INSTALADO]` o `[PENDIENTE]`.

---

## ⚖️ Aviso Legal

> **Solo para pruebas de seguridad autorizadas.** El uso de este framework para atacar objetivos sin consentimiento previo es ilegal. El autor no se hace responsable del mal uso de estas herramientas.

---

<div align="center">
<b>Takizawa Mod — 2024</b><br>
<i>"El conocimiento es poder, pero solo si se usa correctamente."</i>
</div>
