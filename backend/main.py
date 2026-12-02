"""
Módulo de Autenticación (Backend) - FastAPI
============================================
Requerimientos:
1. Diccionario con 3 usuarios.
2. Estructura 'if y else lineal' (expresiones condicionales en una sola línea).
3. Demás estructuras: funciones, bucles for, listas, validaciones y manejo de excepciones (try/except).
"""

import os
import sys
from typing import Dict, Any, List
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# Compatibilidad con terminales de Windows y caracteres especiales
if sys.platform == "win32":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")

app = FastAPI(
    title="Módulo de Login con Diccionario",
    description="API de autenticación pedagógica con estructuras de control y diccionario",
    version="1.0.0"
)

# Permitir comunicación entre frontend y backend (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================================
# 1. DICCIONARIO CON TRES USUARIOS
# =====================================================================
USUARIOS_DB: Dict[str, Dict[str, Any]] = {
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
        "activo": False  # Usuario inactivo para demostrar validación
    }
}

# Modelo para los datos que envía el frontend
class LoginRequest(BaseModel):
    username: str
    password: str


# =====================================================================
# DEMÁS ESTRUCTURAS VISTAS: FUNCIONES
# =====================================================================
def verificar_credenciales(usuario: str, clave: str) -> Dict[str, Any]:
    """
    Función que valida la existencia del usuario y la contraseña en el diccionario.
    Utiliza condicionales tradicionales, listas y excepciones.
    """
    # Lista de nombres de usuario registrados obtenida del diccionario
    usuarios_registrados: List[str] = list(USUARIOS_DB.keys())

    # Validación 1: Verificar si el usuario existe en la lista/diccionario
    if usuario not in usuarios_registrados:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El usuario ingresado no existe en el sistema."
        )

    datos_usuario = USUARIOS_DB[usuario]

    # Validación 2: Verificar contraseña
    if datos_usuario["password"] != clave:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Contraseña incorrecta."
        )

    # Validación 3: Verificar si el usuario está activo
    if not datos_usuario["activo"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="La cuenta de usuario está inactiva. Contacte al administrador."
        )

    return datos_usuario


# =====================================================================
# ENDPOINT POST /api/login: PROCESO DE LOGIN
# =====================================================================
@app.post("/api/login")
def login(credenciales: LoginRequest):
    """
    Endpoint principal para iniciar sesión.
    Demuestra 'if y else lineal' (operador ternario en Python) y try/except.
    """
    try:
        # Normalización del texto (limpieza básica de espacios)
        user_clean = credenciales.username.strip().lower()
        pass_clean = credenciales.password.strip()

        # Validación básica de campos vacíos usando 'if y else lineal'
        campos_validos = True if (user_clean and pass_clean) else False
        if not campos_validos:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El usuario y la contraseña no pueden estar vacíos."
            )

        # Autenticación mediante la función
        usuario_info = verificar_credenciales(user_clean, pass_clean)

        # -------------------------------------------------------------
        # 2. ESTRUCTURA DE 'IF Y ELSE LINEAL' (Expresiones condicionales en 1 línea)
        # Sintaxis en Python: valor_si_verdadero if condicion else valor_si_falso
        # -------------------------------------------------------------
        nivel_permiso = "Acceso Total (Panel de Administración)" if usuario_info["rol"] == "admin" else "Acceso Regular (Panel de Colaborador)"
        estado_texto = "Cuenta Activa" if usuario_info["activo"] else "Cuenta Suspendida"
        saludo_personalizado = f"¡Bienvenido Administrador {usuario_info['nombre']}!" if usuario_info["rol"] == "admin" else f"¡Hola de nuevo, {usuario_info['nombre']}!"

        return {
            "ok": True,
            "mensaje": saludo_personalizado,
            "usuario": {
                "username": user_clean,
                "nombre": usuario_info["nombre"],
                "rol": usuario_info["rol"],
                "correo": usuario_info["correo"],
                "nivel_permiso": nivel_permiso,      # Resultado del if/else lineal
                "estado_cuenta": estado_texto        # Resultado del if/else lineal
            }
        }

    except HTTPException as http_err:
        # Reenviar excepciones HTTP esperadas
        raise http_err
    except Exception as err:
        # Manejo general de excepciones con try/except
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error inesperado en el servidor: {str(err)}"
        )


# =====================================================================
# ENDPOINT GET /api/usuarios: DEMÁS ESTRUCTURAS (BUCLE FOR)
# =====================================================================
@app.get("/api/usuarios")
def listar_usuarios():
    """
    Demuestra el recorrido del diccionario de usuarios usando un bucle 'for'
    y la construcción de una lista de diccionarios con información pública.
    """
    lista_publica: List[Dict[str, Any]] = []

    # Bucle FOR iterando sobre las claves y valores del diccionario
    for username, datos in USUARIOS_DB.items():
        # Uso adicional de if y else lineal para la descripción del estado
        etiqueta_estado = "Disponible" if datos["activo"] else "Bloqueado"

        lista_publica.append({
            "username": username,
            "nombre": datos["nombre"],
            "rol": datos["rol"],
            "estado": etiqueta_estado
        })

    return {
        "total": len(lista_publica),
        "usuarios": lista_publica
    }


# =====================================================================
# SERVIR ARCHIVOS ESTÁTICOS DEL FRONTEND
# =====================================================================
ruta_frontend = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))
if os.path.exists(ruta_frontend):
    app.mount("/", StaticFiles(directory=ruta_frontend, html=True), name="frontend")


if __name__ == "__main__":
    import uvicorn
    from pathlib import Path

    # Asegurar que el directorio raíz del proyecto esté en sys.path
    directorio_raiz = Path(__file__).resolve().parent.parent
    if str(directorio_raiz) not in sys.path:
        sys.path.insert(0, str(directorio_raiz))

    print("\n" + "=" * 55)
    print("  Iniciando Servidor Web FastAPI en http://127.0.0.1:8000")
    print("  Presiona CTRL+C para detener el servidor.")
    print("=" * 55 + "\n")
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)

