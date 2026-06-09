# NeuroMind — Proyecto Django/Python
## Sitio educativo sobre Inteligencia Artificial

---

## ¿Qué incluye el sitio?

- **Landing Page** — presentación del proyecto (pública)
- **Login** — inicio de sesión con usuario y contraseña
- **Dashboard** — panel de navegación (requiere login)
- **Módulo 1** — Definición de IA con 3 autores (McCarthy, Turing, Russell & Norvig)
- **Módulo 2** — Redes Neuronales Artificiales con diagrama visual
- **Módulo 3** — Tipos de redes: CNN, RNN, LSTM, GAN, Transformers, AE/VAE

---

## Pasos para ejecutar en VS Code

### 1. Instalar Python (si no lo tenés)
Descargá Python 3.10+ desde https://python.org

### 2. Abrir la carpeta en VS Code
```
File → Open Folder → seleccioná la carpeta ia_project
```

### 3. Abrir la terminal integrada de VS Code
```
Terminal → New Terminal  (o Ctrl + `)
```

### 4. Instalar Django
```bash
pip install django
```

### 5. Ejecutar el setup inicial (UNA SOLA VEZ)
```bash
python setup.py
```
Esto crea la base de datos y el usuario **admin / admin123**

### 6. Iniciar el servidor
```bash
python manage.py runserver
```

### 7. Abrir el navegador
```
http://127.0.0.1:8000
```

---

## Credenciales de acceso

| Campo    | Valor    |
|----------|----------|
| Usuario  | admin    |
| Contraseña | admin123 |

---

## Estructura del proyecto

```
ia_project/
├── manage.py              ← comando principal de Django
├── setup.py               ← script de configuración inicial
├── ia_project/
│   ├── settings.py        ← configuración del proyecto
│   └── urls.py            ← rutas principales
└── ia_site/
    ├── views.py           ← lógica de cada página
    ├── urls.py            ← rutas de la app
    └── templates/
        └── ia_site/
            ├── base.html          ← plantilla base (nav, estilos)
            ├── landing.html       ← página de inicio pública
            ├── login.html         ← formulario de login
            ├── dashboard.html     ← panel principal
            ├── ia_definition.html ← Módulo 1: Definición de IA
            ├── neural_networks.html ← Módulo 2: Redes Neuronales
            └── network_types.html ← Módulo 3: Tipos de Redes
```

---

## Stack tecnológico
- **Backend:** Python + Django
- **Frontend:** HTML5 + CSS3 (sin frameworks externos)
- **Base de datos:** SQLite (incluida en Django, no requiere instalación extra)
- **Autenticación:** Sistema de auth nativo de Django

---

*Proyecto académico — Inteligencia Artificial y Redes Neuronales*
