# 🐍 Proyecto Python con entorno virtual (venv)

Este proyecto usa Python con un entorno virtual para aislar dependencias.

---

## 📦 Requisitos

- Tener instalado **Python 3.9+**
- Verificar instalación:

```bash
python --version
```

> En algunos sistemas también puedes usar:

```bash
python3 --version
```

---

## 🚀 Instalación del proyecto

### 1. Clonar el repositorio

```bash
git clone <url-del-repo>
cd <nombre-del-proyecto>
```

---

### 2. Crear entorno virtual

```bash
python -m venv venv
```

---

### 3. Activar entorno virtual

**Windows (PowerShell):**

```bash
venv\Scripts\Activate
```

**Windows (CMD):**

```bash
venv\Scripts\activate.bat
```

**Linux / Mac:**

```bash
source venv/bin/activate
```

Cuando esté activo verás algo así:

```bash
(venv) C:\ruta\proyecto>
```

---

### 4. Actualizar pip

```bash
pip install --upgrade pip
```

---

### 5. Instalar dependencias

Si existe `requirements.txt`:

```bash
pip install -r requirements.txt
```

Si no existe:

```bash
pip install <paquete>
```

Ejemplo:

```bash
pip install requests
```

---

## 🧾 Guardar dependencias

Para generar el archivo:

```bash
pip freeze > requirements.txt
```

---

## ▶️ Ejecutar el proyecto

```bash
python main.py
```

---

## 🛑 Desactivar entorno virtual

```bash
deactivate
```

---

## 📁 Estructura recomendada

```
project/
│
├── venv/
├── src/
│   └── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚡ (Opcional) Usar Ollama para agentes

### 1. Instalar Ollama

👉 [Descargar Ollama](https://ollama.com?utm_source=chatgpt.com)

---

### 2. Descargar un modelo

```bash
ollama pull qwen2.5:7b
```

---

### 3. Ejecutar modelo

```bash
ollama run qwen2.5:7b
```

---

### 4. Consumir desde Python (ejemplo básico)

```python
import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen2.5:7b",
        "prompt": "Hola, ¿cómo estás?"
    }
)

print(response.json()["response"])
```

---

## 🧠 Notas importantes

- El entorno `venv` **NO se sube a Git** (ya está en `.gitignore`)
- Siempre activa el entorno antes de trabajar
- Usa `requirements.txt` para compartir dependencias

---

## 📌 Comandos rápidos

```bash
# Crear entorno
python -m venv venv

# Activar
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Instalar deps
pip install -r requirements.txt

# Ejecutar
python main.py
```

---
