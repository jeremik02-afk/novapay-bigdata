# Novaplay Bigdata

Pipeline de Big Data de NovaPay: limpieza, transformación y análisis de datos transaccionales, con carga a MongoDB y visualización en Power BI.

## Requisitos previos

- [Python 3.10+](https://www.python.org/downloads/) instalado y disponible como `python` (o `python3`) en la terminal.
- [Git](https://git-scm.com/downloads) instalado.

## Instalación del entorno local

Sigue estos pasos para levantar el entorno de desarrollo en tu máquina.

### 1. Clonar el repositorio

```bash
git clone https://gitlab.com/big-data-itse/novaplay-bigdata.git
cd novaplay-bigdata
```

### 2. Crear el entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

**macOS / Linux:**
```bash
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (cmd):**
```cmd
.venv\Scripts\activate.bat
```

Cuando el entorno esté activo, verás el prefijo `(.venv)` en tu terminal.

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Verificar la instalación

```bash
python -c "import pandas, numpy, pymongo; print('OK: entorno listo')"
```

Si el comando imprime `OK: entorno listo` sin errores, el entorno quedó correctamente configurado.

Para salir del entorno virtual en cualquier momento, ejecuta `deactivate`.

## Configuración de MongoDB

Este proyecto lee la URI de conexión a MongoDB desde la variable de entorno
`MONGO_URI`. Si no se define, se usa por defecto la conexión local
(`mongodb://localhost:27017/`).

### Configurar la variable de entorno

**macOS / Linux:**
```bash
export MONGO_URI='mongodb+srv://usuario:password@host/'
```

**Windows (cmd):**
```cmd
set MONGO_URI=mongodb+srv://usuario:password@host/
```

**Windows (PowerShell):**
```powershell
$env:MONGO_URI='mongodb+srv://usuario:password@host/'
```

Reemplaza `usuario`, `password` y `host` con las credenciales reales de tu
cluster de MongoDB Atlas (Database Access → connection string).

**Importante:** nunca subas credenciales reales al repositorio. Usa esta
variable de entorno localmente y variables protegidas de GitLab CI/CD
(Settings → CI/CD → Variables) para el pipeline.

## Estructura del proyecto

```
novaplay-bigdata/
├── src/          # Scripts de limpieza, transformación y análisis
├── data/         # Datos crudos y procesados (no versionados)
├── mongo/        # Scripts de carga e índices de MongoDB
├── powerbi/      # Recursos y modelo de Power BI
├── docs/         # Documentación adicional (diseño, capturas)
└── requirements.txt
```

## Contribuir

Antes de abrir un Merge Request, revisa la [guía de contribución](CONTRIBUTING.md), que define convenciones de nomenclatura, flujo de ramas y formato de commits.
