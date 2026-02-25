# Ecommerce Django

Prueba modulo 6 , Desarrollo de Aplicaciones Web con Python Django. Incluye autenticación de usuarios y una vista de productos protegida.

**Autor:** Nicolas Aravena Cruces

## Tecnologías

- Python 3
- Django 5.2
- Bootstrap 5.3

## Cómo ejecutar el proyecto

**1. Clonar o descargar el proyecto**

```bash
git clone <https://github.com/NicoAravena95/Modulo6_Ecommerce>
cd modulo6_Ecommerce
```

**2. Crear y activar el entorno virtual**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate
```

**3. Instalar dependencias**

```bash
pip install django
```

**4. Aplicar migraciones**

```bash
python manage.py migrate
```

**5. Crear superusuario (administrador)**

```bash
python manage.py createsuperuser
```

**6. Correr el servidor**

```bash
python manage.py runserver
```

**7. Abrir en el navegador**

```
http://127.0.0.1:8000/
```

---

## Rutas principales

| Ruta | Descripción | Requiere login |
|------|-------------|:--------------:|
| `/` | Redirige al home | No |
| `/accounts/` | Página de inicio | No |
| `/accounts/login/` | Iniciar sesión | No |
| `/accounts/logout/` | Cerrar sesión | Si |
| `/accounts/dashboard/` | Panel del usuario | Si |
| `/accounts/productos/` | Lista de productos | Si |
| `/admin/` | Panel de administración | Si (admin) |

> **Decisión de la clase** En el punto 3.2 del ejercicio se solicita crear un registro de usuarios utilizando formularios. Por indicaciones de la clase el registro de usuarios fue reemplazado por la gestión de usuarios desde el panel de administración de Django.

---

## Usuarios de prueba

Los siguientes usuarios están disponibles para probar la aplicación:

| Usuario | Email | Contraseña |Rol|
|---------|-------|------------|---|
| `nicolas` | `nicolas@test.cl` | `123456` |`Admin`|
| `loreto` | `loreto@test.cl` | `1234lore` |`usuario comun`|
| `lisette` | `lisette@test.cl` | `1234liss` |`usuario comun`|
| `jordan` | `jordan@test.cl`| `deo12345` |`usuario comun`|
| `italo` | `italo@test.cl`| `1234poro` |`usuario comun`|
| `cristian` | `cristian@test.cl`| `1234queso` |`usuario comun`|

Iniciar sesión en `http://127.0.0.1:8000/accounts/login/` con cualquiera de esas credenciales.

---

## Evidencia

### Registro de usuario (Panel de administración)
![Evidencia 1](evidencia%201.jpg)
![Evidencia 2](evidencia%202.jpg)
![Evidencia 3](evidencia%203.jpg)

### Inicio de sesión
![Login](login.jpg)

### Cierre de sesión
![Logout 1](logout%201.jpg)
![Logout 2](logout%202.jpg)

### Vistas protegidas
![Vista protegida](vistas%20protegidas.jpg)
![Vista protegida 2](vistas%20protegidas%202.jpg)
![Vista protegida 3](vista%20protegida%203.jpg)

---

## Estructura del proyecto

```
modulo6_Ecommerce/
├── ecommerce/           # Configuración del proyecto
│   ├── settings.py
│   └── urls.py
├── accounts/            # App principal
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── accounts/
│           ├── base.html
│           ├── home.html
│           ├── login.html
│           ├── dashboard.html
│           └── productos.html
├── db.sqlite3
└── manage.py
```
