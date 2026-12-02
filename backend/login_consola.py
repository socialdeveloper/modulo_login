"""
Módulo de Login por Consola (Python Puro)
=========================================
Demuestra el uso de:
1. Diccionario con 3 usuarios.
2. Estructura 'if y else lineal' (expresiones ternarias en Python).
3. Demás estructuras: bucles (while, for), funciones, listas, try-except y validación.
"""

import sys
from typing import Dict, Any, List

# Compatibilidad con terminales de Windows y caracteres especiales
if sys.platform == "win32":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")


# =====================================================================
# 1. DICCIONARIO CON 3 USUARIOS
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
        "activo": False  # Demuestra usuario inactivo
    }
}


# =====================================================================
# DEMÁS ESTRUCTURAS VISTAS: FUNCIONES Y BUCLE FOR
# =====================================================================
def mostrar_usuarios_registrados() -> None:
    """Muestra los usuarios disponibles iterando el diccionario con un bucle for."""
    print("\n--- USUARIOS REGISTRADOS EN EL DICCIONARIO ---")
    
    # Bucle 'for' recorriendo ítems del diccionario
    for user_key, info in USUARIOS_DB.items():
        # 'if y else lineal' para definir el texto del estado
        estado = "Activo [OK]" if info["activo"] else "Inactivo [Bloqueado]"
        print(f" * Usuario: {user_key:<10} | Nombre: {info['nombre']:<15} | Estado: {estado}")
    print("----------------------------------------------\n")


def autenticar_usuario(usuario: str, clave: str) -> Dict[str, Any]:
    """
    Valida las credenciales contra el diccionario.
    Usa listas, condicionales y manejo de excepciones con raise ValueError.
    """
    # Lista de nombres de usuario
    claves_existentes: List[str] = list(USUARIOS_DB.keys())

    if usuario not in claves_existentes:
        raise ValueError("El usuario no existe en la base de datos.")

    datos = USUARIOS_DB[usuario]

    if datos["password"] != clave:
        raise ValueError("Contraseña incorrecta.")

    if not datos["activo"]:
        raise PermissionError("Tu cuenta se encuentra inactiva. Contacta al soporte.")

    return datos


# =====================================================================
# BUCLE PRINCIPAL INTERACTIVO (WHILE, TRY-EXCEPT, IF/ELSE LINEAL)
# =====================================================================
def iniciar_modulo_login() -> None:
    """Función principal que ejecuta el flujo interactivo por consola."""
    print("=" * 50)
    print("      BIENVENIDO AL SISTEMA DE AUTENTICACIÓN     ")
    print("=" * 50)

    # Mostrar catálogo de usuarios
    mostrar_usuarios_registrados()

    intentos_restantes = 3

    # Bucle 'while' para control de intentos
    while intentos_restantes > 0:
        # 'if y else lineal' para el formato del texto de intentos
        texto_intentos = "intento restante" if intentos_restantes == 1 else "intentos restantes"
        print(f"Tienes {intentos_restantes} {texto_intentos}.\n")

        try:
            # Captura de datos
            usuario_input = input("Ingresa tu usuario (o 'salir' para terminar): ").strip().lower()

            if usuario_input == "salir":
                print("\nGracias por usar el sistema. ¡Hasta pronto!")
                break

            clave_input = input("Ingresa tu contraseña: ").strip()

            # Validación de campos usando 'if y else lineal'
            es_valido = True if (usuario_input and clave_input) else False
            if not es_valido:
                print("[ERROR] El usuario y la contraseña no pueden estar vacíos.\n")
                continue

            # Llamada a la función de autenticación (dentro de try/except)
            usuario_autenticado = autenticar_usuario(usuario_input, clave_input)

            # -------------------------------------------------------------
            # 2. ESTRUCTURAS DE 'IF Y ELSE LINEAL' (Operador ternario en Python)
            # -------------------------------------------------------------
            rol = usuario_autenticado["rol"]
            tipo_acceso = "ACCESO TOTAL (ADMIN)" if rol == "admin" else "ACCESO LIMITADO (COLABORADOR)"
            mensaje_bienvenida = f"¡Bienvenido, Administrador {usuario_autenticado['nombre']}!" if rol == "admin" else f"¡Bienvenido al sistema, {usuario_autenticado['nombre']}!"

            print("\n" + "=" * 50)
            print("         ¡AUTENTICACIÓN EXITOSA!         ")
            print("=" * 50)
            print(mensaje_bienvenida)
            print(f" * Correo Electrónico: {usuario_autenticado['correo']}")
            print(f" * Rol en la Empresa : {rol.capitalize()}")
            print(f" * Privilegios       : {tipo_acceso}")
            print("=" * 50 + "\n")
            break

        except (ValueError, PermissionError) as error_auth:
            # Manejo de excepciones de autenticación
            print(f"[FALLO]: {error_auth}")
            intentos_restantes -= 1
            if intentos_restantes == 0:
                print("\n[BLOQUEO]: Has superado el número máximo de intentos.")
        except Exception as error_general:
            # Manejo de cualquier excepción no prevista
            print(f"[ERROR INESPERADO]: {error_general}")


if __name__ == "__main__":
    iniciar_modulo_login()
