# SportClub – Sistema de Gestión Deportiva

## Descripción
SportClub es una aplicación de escritorio desarrollada en Python, utilizando el patrón de arquitectura MVC (Modelo-Vista-Controlador), Tkinter y MySQL.

Permite gestionar la información y las operaciones del sistema deportivo.

## Tecnologías utilizadas
- Python
- Tkinter
- MySQL / MariaDB
- XAMPP
- PyMySQL
- Openpyxl
- ReportLab

## Requisitos
- Python 3 instalado.
- XAMPP instalado.
- Servidor MySQL activo.
- PyCharm o un editor compatible.

## Instalación

1. Descargar o clonar el repositorio.
2. Abrir el proyecto en PyCharm.
3. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

4. Iniciar Apache y MySQL desde XAMPP.
5. Abrir phpMyAdmin.
6. Importar el archivo `sql/sportclub.sql`.
7. Configurar las credenciales de conexión en el archivo `.env`.

## Ejecución

Ejecutar el archivo principal del proyecto desde PyCharm.

## Estructura del proyecto

- `models/`: acceso y gestión de datos.
- `views/`: interfaces gráficas.
- `controllers/`: lógica de control.
- `utils/`: utilidades y generación de reportes.
- `sql/`: scripts de la base de datos.
- `requirements.txt`: dependencias del proyecto.

## Seguridad

El proyecto utiliza mecanismos de autenticación y gestión de usuarios. Las credenciales de conexión se configuran mediante variables de entorno.

**Importante:** No subir archivos `.env` ni contraseñas al repositorio.

## Autor
Proyecto académico SportClub.