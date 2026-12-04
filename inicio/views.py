from pathlib import Path
from django.conf import settings
from django.contrib import messages
from django.http import FileResponse, HttpResponse
from django.shortcuts import redirect, render
from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException

EXCEL_PATH = Path(settings.BASE_DIR) / "datos" / "calificaciones.xlsx"
COLUMNAS = ["Nombre", "Grupo", "Parcial 1", "Parcial 2", "Parcial 3"]


def leer_alumnos():
    # Django abre el libro de Excel y lee la hoja llamada "Alumnos".
    if not EXCEL_PATH.exists():
        return []

    libro = load_workbook(EXCEL_PATH, data_only=True)
    if "Alumnos" not in libro.sheetnames:
        return []

    hoja = libro["Alumnos"]
    alumnos = []

    # La fila 1 contiene encabezados; los registros comienzan en la fila 2.
    for numero, fila in enumerate(hoja.iter_rows(min_row=2, values_only=True), start=1):
        if not fila or not fila[0]:
            continue

        nombre = str(fila[0]).strip()
        grupo = str(fila[1] or "Sin grupo").strip()
        calificaciones = []
        for valor in fila[2:5]:
            try:
                nota = float(valor)
            except (TypeError, ValueError):
                nota = 0.0
            calificaciones.append(max(0.0, min(10.0, nota)))

        while len(calificaciones) < 3:
            calificaciones.append(0.0)

        promedio = round(sum(calificaciones) / 3, 1)
        estatus = "Aprobado" if promedio >= 6 else "En riesgo"

        alumnos.append({
            "numero": len(alumnos) + 1,
            "nombre": nombre,
            "grupo": grupo,
            "p1": calificaciones[0],
            "p2": calificaciones[1],
            "p3": calificaciones[2],
            "promedio": promedio,
            "estatus": estatus,
        })
    return alumnos


def index(request):
    alumnos = leer_alumnos()
    total = len(alumnos)
    aprobados = sum(1 for alumno in alumnos if alumno["estatus"] == "Aprobado")
    promedio_grupal = round(sum(a["promedio"] for a in alumnos) / total, 1) if total else 0

    return render(request, "index.html", {
        "alumnos": alumnos,
        "total": total,
        "aprobados": aprobados,
        "en_riesgo": total - aprobados,
        "promedio_grupal": promedio_grupal,
    })


def subir_excel(request):
    if request.method != "POST":
        return redirect("index")

    archivo = request.FILES.get("archivo_excel")
    if not archivo:
        messages.error(request, "Selecciona un archivo de Excel.")
        return redirect("index")

    if not archivo.name.lower().endswith(".xlsx"):
        messages.error(request, "El archivo debe tener formato .xlsx.")
        return redirect("index")

    try:
        # Validamos que sea un Excel legible y que tenga las columnas esperadas.
        libro = load_workbook(archivo, data_only=False)
        if "Alumnos" not in libro.sheetnames:
            messages.error(request, 'El Excel debe contener una hoja llamada "Alumnos".')
            return redirect("index")

        hoja = libro["Alumnos"]
        encabezados = [hoja.cell(1, col).value for col in range(1, 6)]
        if encabezados != COLUMNAS:
            messages.error(
                request,
                "Los encabezados deben ser: Nombre, Grupo, Parcial 1, Parcial 2 y Parcial 3."
            )
            return redirect("index")

        EXCEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        # Se guarda el Excel recibido como el nuevo archivo de datos del sitio.
        archivo.seek(0)
        with open(EXCEL_PATH, "wb") as destino:
            for bloque in archivo.chunks():
                destino.write(bloque)

        messages.success(request, "Excel actualizado. La página ya muestra los nuevos registros.")
    except (InvalidFileException, KeyError, OSError, ValueError):
        messages.error(request, "No se pudo leer el archivo. Verifica que sea un Excel .xlsx válido.")

    return redirect("index")


def descargar_excel(request):
    if not EXCEL_PATH.exists():
        return HttpResponse("Todavía no existe el archivo de calificaciones.", status=404)
    return FileResponse(
        open(EXCEL_PATH, "rb"),
        as_attachment=True,
        filename="calificaciones.xlsx",
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
