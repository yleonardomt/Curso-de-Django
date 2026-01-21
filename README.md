# Curso de  Django

---

## 1. Crear un proyecto Django

Comando:

```bash
django-admin startproject core .
```

### ¿Qué hace este comando?

* Crea un proyecto llamado **core**
* El punto `.` indica que se cree **en la carpeta actual**
* Evita tener carpetas duplicadas

Estructura resultante:

```
proyecto/
├── core/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
```

---

## 2. Ejecutar el servidor de desarrollo

Comando:

```bash
python manage.py runserver
```

### ¿Qué hace?

* Inicia el servidor local de Django
* Por defecto corre en:

```
http://127.0.0.1:8000
```

* Sirve para **desarrollo**, no para producción

Si ves la página de Django con un cohete, todo está correcto.

---

## 3. ¿Para qué sirve `manage.py`?

`manage.py` es el **archivo de control del proyecto**.

Se usa para:

* Ejecutar el servidor
* Crear apps
* Hacer migraciones
* Crear superusuarios

Ejemplos:

```bash
python manage.py startapp web
python manage.py migrate
python manage.py createsuperuser
```

---

## 4. Carpeta `core/` (núcleo del proyecto)

Esta carpeta contiene la **configuración global** de Django.

---

## 5. Explicación de cada archivo

### `__init__.py`

* Indica que la carpeta es un módulo de Python
* No se modifica

---

### `settings.py` (EL MÁS IMPORTANTE)

Archivo de **configuración total del proyecto**.

Aquí se define:

* Apps instaladas
* Base de datos
* Seguridad
* Idioma
* Zona horaria
* Archivos estáticos

Es el **cerebro de Django**.

---

### `urls.py`

Archivo de **rutas principales**.

Define qué vista se ejecuta según la URL.

Ejemplo:

```python
path('', home)
```

---

### `asgi.py`

* Entrada para servidores ASGI
* Usado para WebSockets y apps en tiempo real
* Normalmente no se toca

---

### `wsgi.py`

* Entrada para servidores WSGI
* Usado en producción (Gunicorn, uWSGI)
* No se modifica al inicio

---

## 6. ¿Para qué sirve `settings.py` en detalle?

Funciones principales:

### Seguridad

* `SECRET_KEY`
* `DEBUG`
* `ALLOWED_HOSTS`

### Apps

```python
INSTALLED_APPS = []
```

Aquí se registran todas las apps del proyecto.

---

### Middleware

```python
MIDDLEWARE = []
```

Filtros que procesan cada petición HTTP:

* Seguridad
* Sesiones
* Autenticación
* CSRF

---

### Base de datos

```python
DATABASES = {}
```

Configura SQLite, MySQL o PostgreSQL.

---

### Templates (HTML)

```python
TEMPLATES = []
```

Configura dónde Django busca archivos HTML.

---

### Idioma y hora

```python
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
```

Se puede cambiar a español y hora local.

---

### Archivos estáticos

```python
STATIC_URL = 'static/'
```

Define CSS, JavaScript e imágenes.

---

## 7. Flujo mental de Django

```
URL → View → Template → Response
```

---

## 8. Resumen rápido

* `django-admin startproject core .` → crea el proyecto
* `python manage.py runserver` → inicia el servidor
* `settings.py` → configuración total
* `urls.py` → rutas
* `manage.py` → control del proyecto

---

Este archivo sirve como **base sólida para iniciar cualquier proyecto Django**.
