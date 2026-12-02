/**
 * Módulo de Autenticación (Frontend)
 * ====================================
 * Requerimientos aplicados:
 * 1. Diccionario de respaldo con 3 usuarios.
 * 2. Estructuras de 'if y else lineal' (Operadores ternarios en JS: condicion ? a : b).
 * 3. Demás estructuras: Funciones flecha, bucles (forEach), manipulación del DOM,
 *    peticiones asíncronas (async/await, fetch) y manejo de errores (try/catch).
 */

// =====================================================================
// 1. DICCIONARIO LOCAL (FRONTEND FALLBACK / MODO DEMO)
// =====================================================================
const DICCIONARIO_USUARIOS_FRONT = {
    "julio": {
        password: "123",
        nombre: "Julio Flórez",
        rol: "admin",
        correo: "julio@empresa.com",
        activo: true
    },
    "fernando": {
        password: "456",
        nombre: "Fernando Ruiz",
        rol: "editor",
        correo: "fernando@empresa.com",
        activo: true
    },
    "diego": {
        password: "789",
        nombre: "Diego Morales",
        rol: "usuario",
        correo: "diego@empresa.com",
        activo: false // Inactivo
    }
};

// URL del backend FastAPI (dinámica si se sirve desde servidor HTTP o fallback para archivo local)
const API_URL = (typeof window !== "undefined" && window.location.protocol.startsWith("http"))
    ? `${window.location.origin}/api/login`
    : "http://127.0.0.1:8000/api/login";

// Referencias a elementos del DOM
const formularioLogin = document.getElementById("formularioLogin");
const inputUsuario = document.getElementById("inputUsuario");
const inputPassword = document.getElementById("inputPassword");
const btnIngresar = document.getElementById("btnIngresar");
const textoBoton = document.getElementById("textoBoton");
const cajaAlerta = document.getElementById("cajaAlerta");

// Secciones de vista
const seccionLogin = document.getElementById("seccionLogin");
const seccionDashboard = document.getElementById("seccionDashboard");
const btnCerrarSesion = document.getElementById("btnCerrarSesion");

// Elementos del dashboard
const dashSaludo = document.getElementById("dashSaludo");
const dashNombre = document.getElementById("dashNombre");
const dashUsuario = document.getElementById("dashUsuario");
const dashCorreo = document.getElementById("dashCorreo");
const dashRol = document.getElementById("dashRol");
const dashPermisos = document.getElementById("dashPermisos");
const dashEstado = document.getElementById("dashEstado");


// =====================================================================
// FUNCIÓN PARA MOSTRAR ALERTAS CON 'IF Y ELSE LINEAL'
// =====================================================================
const mostrarAlerta = (mensaje, tipo = "error") => {
    cajaAlerta.textContent = mensaje;
    
    // -----------------------------------------------------------------
    // 2. ESTRUCTURA DE 'IF Y ELSE LINEAL' (Operador ternario en JavaScript)
    // Sintaxis: condicion ? valor_si_verdadero : valor_si_falso
    // -----------------------------------------------------------------
    const claseTipo = (tipo === "exito") ? "alerta--exito" : (tipo === "info" ? "alerta--info" : "alerta--error");

    cajaAlerta.className = `alerta ${claseTipo}`;
    cajaAlerta.classList.remove("alerta--oculta");
};

const ocultarAlerta = () => {
    cajaAlerta.classList.add("alerta--oculta");
};


// =====================================================================
// FUNCIÓN PARA AUTOCOMPLETAR FORMULARIO DESDE LAS TARJETAS
// =====================================================================
function llenarFormulario(usuario, password) {
    inputUsuario.value = usuario;
    inputPassword.value = password;
    ocultarAlerta();
    inputUsuario.focus();
}


// =====================================================================
// AUTENTICACIÓN LOCAL DE RESPALDO (SI EL BACKEND NO ESTÁ ENCENDIDO)
// =====================================================================
function autenticarLocalmente(usuario, password) {
    // Demás estructuras: condicionales y acceso al diccionario
    if (!DICCIONARIO_USUARIOS_FRONT[usuario]) {
        throw new Error("El usuario no existe en el diccionario del sistema.");
    }

    const datos = DICCIONARIO_USUARIOS_FRONT[usuario];

    if (datos.password !== password) {
        throw new Error("Contraseña incorrecta.");
    }

    if (!datos.activo) {
        throw new Error("La cuenta se encuentra inactiva. Contacte al administrador.");
    }

    // 'if y else lineal' para resolver permisos y saludo
    const permisos = (datos.rol === "admin") ? "Acceso Total (Admin)" : "Acceso Regular";
    const saludo = (datos.rol === "admin") ? `¡Bienvenido Administrador ${datos.nombre}!` : `¡Hola, ${datos.nombre}!`;

    return {
        mensaje: saludo,
        usuario: {
            username: usuario,
            nombre: datos.nombre,
            rol: datos.rol,
            correo: datos.correo,
            nivel_permiso: permisos,
            estado_cuenta: "Cuenta Activa"
        }
    };
}


// =====================================================================
// RENDERIZADO DEL DASHBOARD TRAS LOGIN EXITOSO
// =====================================================================
function mostrarDashboard(data) {
    const user = data.usuario;

    // Actualización de textos en el DOM
    dashSaludo.textContent = data.mensaje;
    dashNombre.textContent = user.nombre;
    dashUsuario.textContent = `@${user.username}`;
    dashCorreo.textContent = user.correo;
    dashRol.textContent = user.rol.toUpperCase();
    dashPermisos.textContent = user.nivel_permiso;
    dashEstado.textContent = user.estado_cuenta;

    // 'if y else lineal' para asignar color de badge según el rol y el estado
    dashRol.className = (user.rol === "admin") ? "badge badge--admin" : (user.rol === "editor" ? "badge badge--editor" : "badge badge--usuario");
    dashEstado.className = (user.estado_cuenta === "Cuenta Activa") ? "badge badge--activo" : "badge badge--usuario";

    // Alternar visibilidad de vistas
    seccionLogin.classList.add("tarjeta--oculta");
    seccionDashboard.classList.remove("tarjeta--oculta");
    ocultarAlerta();
}


// =====================================================================
// EVENTO SUBMIT: CONTROL DEL PROCESO DE LOGIN
// =====================================================================
formularioLogin.addEventListener("submit", async (evento) => {
    evento.preventDefault();

    const username = inputUsuario.value.trim().toLowerCase();
    const password = inputPassword.value.trim();

    // -----------------------------------------------------------------
    // 'IF Y ELSE LINEAL': Validación de campos requeridos
    // -----------------------------------------------------------------
    const formularioInvalido = (!username || !password) ? true : false;
    if (formularioInvalido) {
        mostrarAlerta("Por favor complete todos los campos.", "error");
        return;
    }

    // 'if y else lineal' para cambiar el estado del botón durante la carga
    textoBoton.textContent = "Verificando...";
    btnIngresar.disabled = true;

    try {
        // Intentar conectar con la API de FastAPI (Backend)
        const respuestaHttp = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        });

        const resultado = await respuestaHttp.json();

        // -------------------------------------------------------------
        // 'IF Y ELSE LINEAL' para evaluar la respuesta HTTP
        // -------------------------------------------------------------
        const esRespuestaExitosa = respuestaHttp.ok ? true : false;

        if (esRespuestaExitosa) {
            mostrarAlerta("Autenticado correctamente con el servidor Backend (FastAPI).", "exito");
            setTimeout(() => {
                mostrarDashboard(resultado);
            }, 500);
        } else {
            // Error devuelto por la API
            const mensajeError = resultado.detail ? resultado.detail : "Error al autenticar.";
            mostrarAlerta(mensajeError, "error");
        }

    } catch (errorConexion) {
        // Si no se puede conectar al backend (por ejemplo si el servidor no está corriendo),
        // recurrimos al modo local demostrativo para que la app no falle.
        console.warn("Backend no disponible. Usando autenticación local con diccionario:", errorConexion);

        try {
            const authLocal = autenticarLocalmente(username, password);
            mostrarAlerta("Autenticación local completada (Modo de demostración).", "info");
            setTimeout(() => {
                mostrarDashboard(authLocal);
            }, 600);
        } catch (errorLocal) {
            mostrarAlerta(errorLocal.message, "error");
        }

    } finally {
        // Restaurar estado del botón con 'if y else lineal'
        textoBoton.textContent = "Ingresar al Sistema";
        btnIngresar.disabled = false;
    }
});


// =====================================================================
// EVENTO CERRAR SESIÓN
// =====================================================================
btnCerrarSesion.addEventListener("click", () => {
    // Resetear formulario
    formularioLogin.reset();
    seccionDashboard.classList.add("tarjeta--oculta");
    seccionLogin.classList.remove("tarjeta--oculta");
    mostrarAlerta("Sesión cerrada correctamente.", "info");
});
