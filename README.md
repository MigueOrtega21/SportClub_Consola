# SportClub – Sistema de Gestión Deportiva

## Descripción
SportClub es una aplicación de escritorio desarrollada en Python mediante el patrón de arquitectura MVC (Modelo-Vista-Controlador), utilizando Tkinter y MySQL.

Permite gestionar información deportiva, usuarios, entrenamientos y operaciones del sistema.

## Tecnologías utilizadas
- Python
- Tkinter
- MySQL / MariaDB
- XAMPP
- PyMySQL
- Openpyxl
- ReportLab

## Requisitos
- Python 3.
- XAMPP.
- Servidor MySQL activo.
- Dependencias instaladas.

## Instalación
1. Descargar o clonar el repositorio.
2. Abrir el proyecto en PyCharm.
3. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

4. Iniciar MySQL desde XAMPP.
5. Abrir phpMyAdmin.
6. Importar `sql/sportclub.sql`.
7. Configurar las credenciales de conexión según la configuración del proyecto.

## Ejecución
Ejecutar el archivo `app.py` desde la carpeta principal del proyecto.

## Estructura del proyecto
- `models/`: gestión y acceso a datos.
- `views/`: interfaces gráficas.
- `controllers/`: lógica de control.
- `utils/`: utilidades y seguridad.
- `sql/`: scripts de base de datos.
- `ejemplos/`: reportes de ejemplo.
- `requirements.txt`: dependencias.

## Seguridad
- Autenticación de usuarios.
- Contraseñas protegidas mediante PBKDF2-HMAC-SHA256.
- Manejo de roles: administrador y operador.
- Credenciales de conexión configuradas fuera del código fuente.

**Importante:** No publicar archivos `.env`, contraseñas ni datos sensibles.

## Autor
Proyecto académico SportClub.