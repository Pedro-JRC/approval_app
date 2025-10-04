# Sistema de Aprobaciones

Este proyecto implementa una aplicación web moderna de aprobaciones construida con **Django** y una línea de tiempo interactiva.  Utiliza el panel de administración de Django para gestionar usuarios, grupos, roles y permisos.  La base de datos se crea automáticamente al aplicar las migraciones, por lo que no se necesitan scripts adicionales.  La línea de tiempo usa la biblioteca **vis‑timeline**, que ofrece eventos interactivos y personalizables.

## Justificación tecnológica

- **Django** proporciona un potente sistema de autenticación y autorización, con modelos incorporados para usuarios y grupos.  Según la documentación, este sistema permite verificar credenciales y definir acciones permitidas a cada usuario mediante permisos y grupos【148145146661580†L209-L215】.  Además, la base de datos de usuarios y permisos se genera automáticamente al ejecutar `python manage.py migrate`【148145146661580†L244-L246】.
- El panel de administración de Django lee los metadatos de los modelos y genera una interfaz de administración lista para usar, permitiendo a los usuarios de confianza gestionar el contenido del sitio【758636314711627†L70-L82】.  Este panel es altamente personalizable y está pensado para herramientas de administración interna【758636314711627†L70-L82】.
- Para la línea de tiempo se utiliza la biblioteca **vis‑timeline**, una solución moderna y flexible basada en JavaScript.  Cada evento se renderiza de forma interactiva con posibilidad de desplazamiento y zoom, ofreciendo un aspecto profesional sin necesidad de crear componentes desde cero.

## Funcionalidades

- Registro e inicio de sesión de usuarios.
- Gestión de **grupos**, **roles** y **permisos** desde el panel de administración.
- Creación de solicitudes de aprobación por parte de cualquier usuario autenticado.
- Cambios de estado (pendiente, aprobado, rechazado, cancelado) disponibles para usuarios con rol de **Aprobador** o personal de administración.
- Historial de cambios con sello de tiempo y usuario responsable.
- Línea de tiempo interactiva en cada solicitud que visualiza los cambios de estado.

## Estructura del proyecto

```
approval_app/
├── approval_system/     # Configuración del proyecto Django
├── approvals/           # Aplicación principal con modelos, vistas y plantillas
├── static/              # Archivos estáticos (CSS)
├── templates/           # Plantillas globales (no utilizadas en esta versión)
├── manage.py            # Herramienta de línea de comandos de Django
├── requirements.txt     # Dependencias de Python
└── README.md            # Este documento
```

### Modelos principales

- `ApprovalRequest`: representa una solicitud que requiere aprobación.  Contiene título, descripción, usuario creador, estado y fechas de creación/modificación.
- `ApprovalHistory`: registra cada cambio de estado de una solicitud, quién lo hizo y cuándo.

### Vistas

- **Panel de control** (`/`): lista las solicitudes existentes, muestra su estado y permite acceder al detalle de cada una.
- **Registrar** (`/registro/`): formulario para crear un nuevo usuario.
- **Iniciar sesión** (`/login/`): autenticación de usuarios existentes.
- **Nueva solicitud** (`/solicitud/nueva/`): formulario para crear una solicitud de aprobación.
- **Detalle de solicitud** (`/solicitud/<id>/`): muestra los datos de la solicitud, su historial y la línea de tiempo; permite cambiar el estado si el usuario tiene permisos.

## Configuración y puesta en marcha

1. **Requisitos previos:**
   - Python ≥ 3.10.
   - `pip` para instalar dependencias.
   - Opcional: entorno virtual (`virtualenv`, `venv`).

2. **Crear y activar un entorno virtual (opcional pero recomendado):**

   ```bash
   python -m venv env
   source env/bin/activate  # En Windows use `env\Scripts\activate`.
   ```

3. **Instalar dependencias:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno (opcional):**

   - `DJANGO_SECRET_KEY`: clave secreta para Django.
   - `DJANGO_DEBUG`: establecer en `false` en producción.

5. **Inicializar la base de datos:**

   ```bash
   python manage.py migrate
   ```

   Este comando crea las tablas necesarias, incluidas las de usuarios y permisos【148145146661580†L244-L246】.

6. **Crear un superusuario (administrador):**

   ```bash
   python manage.py createsuperuser
   ```

   Siga las instrucciones para definir nombre de usuario y contraseña.

7. **Ejecutar el servidor de desarrollo:**

   ```bash
   python manage.py runserver
   ```

8. **Acceder a la aplicación:**

   - Navegue a `http://127.0.0.1:8000/` para utilizar la aplicación.
   - Inicie sesión o regístrese para crear solicitudes.
   - El **panel de administración** está en `http://127.0.0.1:8000/admin/`.

9. **Configurar grupos y roles:**

   - Ingrese al panel de administración con su superusuario.
   - Cree un grupo llamado **Solicitante** y otro llamado **Aprobador** desde la sección "Groups" del panel.  Asigne usuarios a estos grupos según su rol.
   - Los usuarios en el grupo *Aprobador* (o con la marca *is_staff*) pueden cambiar el estado de las solicitudes.

## Línea de tiempo interactiva

Para cada solicitud, la vista de detalle genera un conjunto de eventos que alimenta la biblioteca **vis‑timeline**.  Este componente renderiza los cambios de estado de forma cronológica e interactiva.  Los usuarios pueden desplazarse y hacer zoom en la línea de tiempo para ver la evolución de la solicitud.

## Personalización

- Puede editar los modelos o plantillas en el directorio `approvals/` para adaptarlos a sus necesidades.
- Para más personalización del panel de administración, consulte la documentación oficial de Django, que destaca cómo el panel se genera automáticamente a partir de los modelos【758636314711627†L70-L82】 y se puede extender con múltiples ganchos de personalización.

## Licencia

Este proyecto se proporciona como ejemplo educativo y puede modificarse libremente para su uso particular.