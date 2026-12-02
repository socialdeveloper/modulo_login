# Módulo de Autenticación con Diccionario (Backend + Frontend)

Este proyecto implementa un sistema completo de **Login (Inicio de Sesión)** cumpliendo con todos los requerimientos académicos:
1. **Diccionario con 3 usuarios** (credenciales, roles y estados).
2. **Estructuras de IF y ELSE lineal** (expresiones ternarias de una línea) tanto en Python como en JavaScript.
3. **Demás estructuras vistas**: Bucles `for` y `while`, funciones con parámetros y retorno, listas, manejo de excepciones (`try/except` y `try/catch`) y manipulación del DOM.

---

## 📁 Estructura del Proyecto

```text
modulo_login/
├── backend/
│   ├── main.py             # Servidor API FastAPI con CORS y endpoints
│   └── login_consola.py    # Script interactivo para terminal en Python puro
├── frontend/
│   ├── index.html          # Interfaz de usuario con formulario y dashboard
│   ├── styles.css          # Estilos modernos con Flexbox y variables CSS
│   └── script.js           # Lógica cliente con fetch, IF/ELSE lineal y modo demo
└── README.md               # Documentación y guía de uso
```

---

## 📋 Cumplimiento de Requerimientos

### 1. Diccionario con Tres Usuarios
Definido en `backend/main.py`, `backend/login_consola.py` y `frontend/script.js`:
```python
USUARIOS_DB = {
    "julio": {
        "password": "123",
        "nombre": "Julio Flórez",
        "rol": "admin",
        "correo": "julio@empresa.com",
        "activo": True
    },
    "fernando": {
        "password": "456",
        "nombre": "Fernando Ruiz",
        "rol": "editor",
        "correo": "fernando@empresa.com",
        "activo": True
    },
    "diego": {
        "password": "789",
        "nombre": "Diego Morales",
        "rol": "usuario",
        "correo": "diego@empresa.com",
        "activo": False  # Cuenta inactiva para probar validación
    }
}
```

### 2. Estructuras de "IF y ELSE lineal" (Ternario)

#### En Backend (Python):
Sintaxis: `valor_si_verdadero if condicion else valor_si_falso`
```python
# Ejemplo en backend/main.py y backend/login_consola.py:
nivel_permiso = "Acceso Total (Admin)" if usuario["rol"] == "admin" else "Acceso Regular"
estado_texto = "Cuenta Activa" if usuario["activo"] else "Cuenta Suspendida"
saludo = f"¡Bienvenido Admin {usuario['nombre']}!" if usuario["rol"] == "admin" else f"¡Hola {usuario['nombre']}!"
```

#### En Frontend (JavaScript):
Sintaxis: `condicion ? valor_si_verdadero : valor_si_falso`
```javascript
// Ejemplo en frontend/script.js:
const claseTipo = (tipo === "exito") ? "alerta--exito" : "alerta--error";
const permisos = (datos.rol === "admin") ? "Acceso Total (Admin)" : "Acceso Regular";
const formularioInvalido = (!username || !password) ? true : false;
```

### 3. Demás Estructuras Vistas
- **Funciones:** `verificar_credenciales()`, `listar_usuarios()`, `mostrarDashboard()`, etc.
- **Bucles:**
  - `for username, datos in USUARIOS_DB.items():` (Recorrido de diccionarios en Python).
  - `while intentos_restantes > 0:` (Control de intentos en consola).
- **Listas:** `list(USUARIOS_DB.keys())` para validar pertenencia.
- **Manejo de Excepciones:** Bloques `try ... except` con captura de `HTTPException`, `ValueError` y `PermissionError` en Python; `try ... catch` en JavaScript.
- **Peticiones HTTP Asíncronas:** `fetch()` con `async/await`.

---

## Ejecutar el Proyecto

### Opción A: Ejecutar Servidor Backend Completo (FastAPI + Web)
1. Abre una terminal en la carpeta del proyecto:
   ```bash
   cd c:\Users\Aprendiz.ITACDMCAPRE035\Desktop\modulo_login
   ```
2. Inicia el servidor con Python directamente:
   ```bash
   python backend/main.py
   ```
   *O con Uvicorn:*
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
3. Abre tu navegador web en:
   ```text
   http://127.0.0.1:8000
   ```
   *FastAPI servirá la aplicación web y los endpoints API automáticamente.*

---

### Opción B: Ejecutar la Versión de Terminal / Consola (Python Puro)
Si necesitas mostrar el ejercicio directamente en la terminal sin levantar servidor web:
```bash
python backend/login_consola.py
```
Permite ingresar usuario y contraseña interactivamente, tiene control de 3 intentos y validación de usuario inactivo.

---

### Opción C: Abrir el Frontend Directamente
Puedes abrir directamente el archivo `frontend/index.html` haciendo doble clic sobre él en tu explorador de archivos o abriéndolo con Live Server / Navegador. La aplicación incluye un **modo de demostración automático** con el diccionario local si el servidor backend no está encendido.
