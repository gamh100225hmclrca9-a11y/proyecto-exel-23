PORTAL ACADEMICO CECyTEM - DJANGO + EXCEL
========================================

REQUISITOS
- Python 3.10 o posterior
- Microsoft Excel o LibreOffice (para editar el archivo .xlsx)

1. ABRIR EL PROYECTO
   Extrae el ZIP.
   Abre la carpeta portal_academico_cecytem en VS Code.
   Abre una terminal en esa carpeta.

2. CREAR ENTORNO VIRTUAL (recomendado)
   Windows:
      py -m venv venv
      venv\Scripts\activate

3. INSTALAR LIBRERIAS
      pip install -r requirements.txt

4. INICIAR DJANGO
      python manage.py migrate
      python manage.py runserver

5. ABRIR EN EL NAVEGADOR
   http://127.0.0.1:8000/

COMO SE CONECTAN DJANGO Y EXCEL
--------------------------------
El archivo de datos se encuentra en:
   datos/calificaciones.xlsx

La hoja debe llamarse:
   Alumnos

La primera fila debe tener EXACTAMENTE estos encabezados:
   Nombre | Grupo | Parcial 1 | Parcial 2 | Parcial 3

Cada fila siguiente representa un alumno.
Las calificaciones deben ser números de 0 a 10.

Cuando visitas la página:
1. inicio/views.py utiliza openpyxl para abrir calificaciones.xlsx.
2. Lee los nombres, grupos y tres parciales.
3. Python calcula el promedio de cada alumno y su estatus.
4. Django envía esos datos a inicio/templates/inicio/index.html.
5. El navegador muestra la tabla, las estadísticas y los filtros.

COMO MODIFICAR LOS DATOS
------------------------
OPCION A - Editar el Excel directamente:
1. Abre datos/calificaciones.xlsx con Excel.
2. Cambia nombres, grupos o calificaciones.
3. Guarda el archivo.
4. Actualiza el navegador (F5).

OPCION B - Subir un Excel actualizado desde la página:
1. Prepara otro archivo .xlsx con la misma hoja y encabezados.
2. En el portal, usa "Seleccionar archivo Excel".
3. Pulsa "Actualizar desde Excel".
4. Django reemplaza datos/calificaciones.xlsx por el archivo recibido.
5. La página se actualiza y puedes descargar el Excel vigente.

IMPORTANTE
- No cambies el nombre de la hoja "Alumnos".
- No cambies los encabezados.
- El archivo debe ser .xlsx, no .xls ni .csv.
- Haz una copia de seguridad antes de reemplazar el archivo.
- Este proyecto es una demostración escolar. Para publicar en internet con datos reales,
  agrega inicio de sesión, permisos y protección del archivo. No publiques calificaciones
  personales sin autorización.

ESTRUCTURA
-----------
config/                  Configuración principal de Django
inicio/                  Aplicación principal
  templates/inicio/      Plantilla HTML adaptada a Django
  views.py               Lee y recibe el archivo Excel
  urls.py                Direcciones de la aplicación
datos/calificaciones.xlsx  Archivo de Excel con los 30 alumnos
manage.py                Comando de Django
requirements.txt         Librerías necesarias


ESTRUCTURA HTML Y ARCHIVOS ESTATICOS
------------------------------------
Las plantillas HTML están en la carpeta templates:
- base.html contiene la estructura general, encabezado, pie y enlaces a los archivos estáticos.
- index.html contiene el contenido del portal y hereda de base.html con:
  {% extends 'base.html' %}

Los recursos están separados dentro de static:
- static/css/style.css: todos los estilos.
- static/js/script.js: buscador y filtro.
- static/img/: imágenes que quieras agregar.

Django encuentra estas carpetas mediante TEMPLATES['DIRS'] y STATICFILES_DIRS
en config/settings.py. En las plantillas, los archivos se llaman usando
{% static 'css/style.css' %} y {% static 'js/script.js' %}.
