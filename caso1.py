from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.utils import column_index_from_string

from base_dados import Maquina, Potencia, Tiempo

# Lista en memoria que usan caso2.py y caso3.py desde body.py
lista_maquina = []

# Control interno:
# - _pendientes_guardar: máquinas recién leídas aún no añadidas al Excel BD
# - _filas_bd: fila exacta en el Excel BD para cada máquina de lista_maquina
_pendientes_guardar = []
_filas_bd = []

# ==============================================================================
# PREDEFINICIÓN DEL EXCEL (ajusta estos valores si tu plantilla es diferente)
# ==============================================================================
ARCHIVO_BD = "base_datos_maquinas.xlsx"   # Nombre o ruta del Excel base de datos
HOJA_ENTRADA = None                       # None = hoja activa, o pon ej. "Hoja1"
HOJA_BD = "Maquinas"                      # Nombre de la hoja en el Excel BD
FILA_INICIO = 2                           # Fila donde empiezan los datos en el Excel de entrada
FILA_INICIO_BD = 2                        # Fila donde empiezan los datos en la BD (1 = cabeceras)

# Mapeo: campo -> columna en el Excel de entrada
MAPEO_COLUMNAS = {
    "nom":                  "A",
    "pot_arranque":         "B",
    "pot_media":            "C",
    "pot_maxima":           "D",
    "pot_acabado":          "E",
    "t_arranque":           "F",
    "t_medio":              "G",
    "t_maximo":             "H",
    "t_acabado":            "I",
    "voltaje_alimentacion": "J",
    "coeficiente":          "K",
}

# Cabeceras del Excel base de datos
CABECERAS_BD = [
    "Nombre",
    "Potencia arranque",
    "Potencia media",
    "Potencia maxima",
    "Potencia acabado",
    "Tiempo arranque",
    "Tiempo medio",
    "Tiempo maximo",
    "Tiempo acabado",
    "Voltaje alimentacion",
    "Coeficiente",
]


def _a_numero(valor, defecto=0.0):
    """Convierte el valor de una celda Excel a float (admite coma decimal)."""
    if valor is None or valor == "":
        return defecto
    if isinstance(valor, (int, float)):
        return float(valor)
    try:
        return float(str(valor).strip().replace(",", "."))
    except ValueError:
        return defecto


def _maquina_a_fila(m):
    """Devuelve los 11 campos de la máquina en el orden de CABECERAS_BD."""
    return [
        m.nom,
        m.potencia.arranque,
        m.potencia.media,
        m.potencia.maxima,
        m.potencia.acabado,
        m.tiempo.arranque,
        m.tiempo.medio,
        m.tiempo.maximo,
        m.tiempo.acabado,
        m.voltaje_alimentacion,
        m.coeficiente,
    ]


def _aplicar_fila_a_maquina(m, valores):
    """Restaura los 11 valores de una máquina (útil si falla el guardado en edición)."""
    m.nom = valores[0]
    m.potencia.arranque = valores[1]
    m.potencia.media = valores[2]
    m.potencia.maxima = valores[3]
    m.potencia.acabado = valores[4]
    m.tiempo.arranque = valores[5]
    m.tiempo.medio = valores[6]
    m.tiempo.maximo = valores[7]
    m.tiempo.acabado = valores[8]
    m.voltaje_alimentacion = valores[9]
    m.coeficiente = valores[10]


def _ultima_fila_con_datos(ws):
    """Devuelve la última fila con datos reales (ignora filas vacías con formato)."""
    max_col = max(ws.max_column, len(CABECERAS_BD))
    for fila in range(ws.max_row, 0, -1):
        for col in range(1, max_col + 1):
            valor = ws.cell(row=fila, column=col).value
            if valor is not None and str(valor).strip() != "":
                return fila
    return 0


def _cargar_desde_bd(ruta_bd=None):
    """Carga todas las máquinas del Excel BD en lista_maquina y registra su fila real."""
    ruta_destino = Path(ruta_bd if ruta_bd is not None else ARCHIVO_BD)
    if not ruta_destino.is_file():
        return False

    try:
        wb = load_workbook(ruta_destino, data_only=True)
    except Exception as e:
        print(f"Error al leer la base de datos '{ruta_destino}': {e}")
        return False

    try:
        if HOJA_BD not in wb.sheetnames:
            return False
        ws = wb[HOJA_BD]
        lista_maquina.clear()
        _filas_bd.clear()

        for fila in range(FILA_INICIO_BD, ws.max_row + 1):
            nombre = ws.cell(row=fila, column=1).value
            if nombre is None or str(nombre).strip() == "":
                continue

            potencia = Potencia(
                arranque=_a_numero(ws.cell(row=fila, column=2).value),
                media=_a_numero(ws.cell(row=fila, column=3).value),
                maxima=_a_numero(ws.cell(row=fila, column=4).value),
                acabado=_a_numero(ws.cell(row=fila, column=5).value),
            )

            # Argumentos por nombre porque Tiempo.__init__ lleva (arranque, maximo, acabado, medio)
            tiempo = Tiempo(
                arranque=_a_numero(ws.cell(row=fila, column=6).value),
                medio=_a_numero(ws.cell(row=fila, column=7).value),
                maximo=_a_numero(ws.cell(row=fila, column=8).value),
                acabado=_a_numero(ws.cell(row=fila, column=9).value),
            )

            maquina = Maquina(
                nom=str(nombre).strip(),
                potencia=potencia,
                tiempo=tiempo,
                voltaje_alimentacion=_a_numero(ws.cell(row=fila, column=10).value),
                coeficiente=_a_numero(ws.cell(row=fila, column=11).value),
            )
            lista_maquina.append(maquina)
            _filas_bd.append(fila)
    finally:
        wb.close()

    return True


def _actualizar_fila_bd(fila_excel, maquina, ruta_bd=None):
    """Sobrescribe únicamente la fila indicada en el Excel BD (usada solo por editar)."""
    ruta_destino = Path(ruta_bd if ruta_bd is not None else ARCHIVO_BD)
    if not ruta_destino.is_file():
        print(f"Error: No se encontró la base de datos '{ruta_destino}' para editar.")
        return False

    try:
        # Sin data_only para conservar fórmulas y otras hojas (ej. Panel_BD)
        wb = load_workbook(ruta_destino)
    except PermissionError:
        print(f"Error: Cierra '{ruta_destino}' en Excel antes de editar.")
        return False
    except Exception as e:
        print(f"Error al abrir la base de datos para editar: {e}")
        return False

    try:
        if HOJA_BD not in wb.sheetnames:
            print(f"Error: No existe la hoja '{HOJA_BD}' en '{ruta_destino}'.")
            return False
        ws = wb[HOJA_BD]
        for col, valor in enumerate(_maquina_a_fila(maquina), start=1):
            ws.cell(row=fila_excel, column=col, value=valor)
        wb.save(ruta_destino)
        print(f"Fila {fila_excel} actualizada en: {ruta_destino.resolve()}")
        return True
    except PermissionError:
        print(f"Error: Cierra '{ruta_destino}' en Excel antes de editar.")
        return False
    except Exception as e:
        print(f"Error al guardar la edición en la base de datos: {e}")
        return False
    finally:
        wb.close()


def leer():
    # Limpia espacios y comillas (útil si usas "Copiar como ruta de acceso" en Windows)
    ruta_texto = input(
        r"Introduce la ruta del archivo Excel (ej. C:\Users\TuUsuario\Desktop\datos.xlsx): "
    ).strip().strip('"').strip("'")

    ruta = Path(ruta_texto)

    if not ruta.is_file():
        print(f"Error: No se encontró el archivo en '{ruta}'.")
        return False

    if ruta.suffix.lower() not in (".xlsx", ".xlsm"):
        print("Error: Formato no válido. Usa un archivo .xlsx o .xlsm.")
        return False

    try:
        # data_only=True lee el resultado calculado si las celdas tienen fórmulas
        wb = load_workbook(ruta, data_only=True)
    except Exception as e:
        print(f"Error al abrir el Excel: {e}")
        return False

    nuevas_maquinas = []
    try:
        if HOJA_ENTRADA is not None:
            if HOJA_ENTRADA not in wb.sheetnames:
                print(f"Error: No existe la hoja '{HOJA_ENTRADA}'. Disponibles: {wb.sheetnames}")
                return False
            ws = wb[HOJA_ENTRADA]
        else:
            ws = wb.active

        cols = {campo: column_index_from_string(letra) for campo, letra in MAPEO_COLUMNAS.items()}

        for fila in range(FILA_INICIO, ws.max_row + 1):
            nombre = ws.cell(row=fila, column=cols["nom"]).value

            # Ignora filas sin nombre de máquina
            if nombre is None or str(nombre).strip() == "":
                continue

            potencia = Potencia(
                arranque=_a_numero(ws.cell(row=fila, column=cols["pot_arranque"]).value),
                media=_a_numero(ws.cell(row=fila, column=cols["pot_media"]).value),
                maxima=_a_numero(ws.cell(row=fila, column=cols["pot_maxima"]).value),
                acabado=_a_numero(ws.cell(row=fila, column=cols["pot_acabado"]).value),
            )

            # Argumentos por nombre porque Tiempo.__init__ lleva el orden (arranque, maximo, acabado, medio)
            tiempo = Tiempo(
                arranque=_a_numero(ws.cell(row=fila, column=cols["t_arranque"]).value),
                medio=_a_numero(ws.cell(row=fila, column=cols["t_medio"]).value),
                maximo=_a_numero(ws.cell(row=fila, column=cols["t_maximo"]).value),
                acabado=_a_numero(ws.cell(row=fila, column=cols["t_acabado"]).value),
            )

            maquina = Maquina(
                nom=str(nombre).strip(),
                potencia=potencia,
                tiempo=tiempo,
                voltaje_alimentacion=_a_numero(ws.cell(row=fila, column=cols["voltaje_alimentacion"]).value),
                coeficiente=_a_numero(ws.cell(row=fila, column=cols["coeficiente"]).value),
            )
            nuevas_maquinas.append(maquina)
    finally:
        wb.close()

    if not nuevas_maquinas:
        print("Aviso: No se encontraron filas con datos válidos en el Excel.")
        return False

    print(f"Se leyeron {len(nuevas_maquinas)} máquina(s) correctamente.")
    _pendientes_guardar.clear()
    _pendientes_guardar.extend(nuevas_maquinas)

    guardado_ok = guardar()
    if not guardado_ok:
        _pendientes_guardar.clear()
        print("No se pudieron añadir las máquinas a la base de datos.")
        return False

    return True


def guardar(nuevas=None, ruta_bd=None):
    """
    Solo añade máquinas nuevas en filas libres al final del Excel BD.
    Si el archivo no existe, lo crea con sus cabeceras.
    Nunca sobrescribe ni borra filas existentes.
    """
    ruta_destino = Path(ruta_bd if ruta_bd is not None else ARCHIVO_BD)
    a_guardar = list(nuevas) if nuevas is not None else list(_pendientes_guardar)
    archivo_existia = ruta_destino.is_file()

    # Si ya existe el Excel y no hay máquinas nuevas pendientes, no toca el archivo
    # (evita duplicados cuando body.py llama a guardar() justo después de correcion())
    if archivo_existia and not a_guardar:
        print("No hay máquinas nuevas pendientes de añadir a filas libres.")
        return True

    wb = None
    try:
        if archivo_existia:
            # Abrir sin data_only para conservar fórmulas, estilos y hojas extra
            wb = load_workbook(ruta_destino)
            if HOJA_BD in wb.sheetnames:
                ws = wb[HOJA_BD]
            else:
                ws = wb.create_sheet(title=HOJA_BD)

            ultima = _ultima_fila_con_datos(ws)
            if ultima == 0:
                for col, titulo in enumerate(CABECERAS_BD, start=1):
                    ws.cell(row=1, column=col, value=titulo)
                fila_libre = FILA_INICIO_BD
            else:
                fila_libre = max(ultima + 1, FILA_INICIO_BD)
        else:
            ruta_destino.parent.mkdir(parents=True, exist_ok=True)
            wb = Workbook()
            ws = wb.active
            ws.title = HOJA_BD
            for col, titulo in enumerate(CABECERAS_BD, start=1):
                ws.cell(row=1, column=col, value=titulo)
            fila_libre = FILA_INICIO_BD

        fila_inicial = fila_libre
        for m in a_guardar:
            for col, valor in enumerate(_maquina_a_fila(m), start=1):
                ws.cell(row=fila_libre, column=col, value=valor)
            fila_libre += 1

        wb.save(ruta_destino)
    except PermissionError:
        print(f"Error: Cierra '{ruta_destino}' en Excel antes de guardar.")
        return False
    except Exception as e:
        print(f"Error al guardar la base de datos: {e}")
        return False
    finally:
        if wb is not None:
            wb.close()

    if nuevas is None:
        _pendientes_guardar.clear()

    _cargar_desde_bd(ruta_destino)

    if not archivo_existia:
        print(f"Base de datos creada en: {ruta_destino.resolve()}")
    if a_guardar:
        fila_final = fila_libre - 1
        print(f"Se añadieron {len(a_guardar)} máquina(s) en las filas {fila_inicial}-{fila_final} de '{ruta_destino.name}'.")
    return True


def _pedir_numero(etiqueta, valor_actual):
    """Pide un número >= 0 por consola (admite punto o coma decimal)."""
    while True:
        entrada = input(f"Nuevo valor para {etiqueta} (actual: {valor_actual}): ").strip()
        try:
            numero = float(entrada.replace(",", "."))
            if numero < 0:
                print("Error: el valor debe ser mayor o igual que 0.")
                continue
            return numero
        except ValueError:
            print("Error: introduce un número válido (puedes usar punto o coma decimal).")


def _imprimir_maquina(indice, m, numerado=False):
    """Muestra el nombre y todos los datos de una máquina en orden."""
    print(f"\n--- Máquina {indice}: {m.nom} ---")
    campos = [
        ("Nombre", m.nom),
        ("Potencia arranque", m.potencia.arranque),
        ("Potencia media", m.potencia.media),
        ("Potencia máxima", m.potencia.maxima),
        ("Potencia acabado", m.potencia.acabado),
        ("Tiempo arranque", m.tiempo.arranque),
        ("Tiempo medio", m.tiempo.medio),
        ("Tiempo máximo", m.tiempo.maximo),
        ("Tiempo acabado", m.tiempo.acabado),
        ("Voltaje alimentación", m.voltaje_alimentacion),
        ("Coeficiente", m.coeficiente),
    ]
    for n, (etiqueta, valor) in enumerate(campos, start=1):
        prefijo = f"{n:>2}. " if numerado else "  - "
        print(f"{prefijo}{etiqueta:<22}: {valor}")


def mostrar():
    if not lista_maquina:
        print("\nNo hay datos de máquinas cargados.")
        return

    print("\n========================================================")
    print(f" DATOS DE LAS MÁQUINAS ({len(lista_maquina)} cargada(s))")
    print("========================================================")
    for i, m in enumerate(lista_maquina, start=1):
        _imprimir_maquina(i, m, numerado=False)
    print()


def editar():
    """Única función que modifica filas ya existentes en el Excel base de datos."""
    if not lista_maquina and Path(ARCHIVO_BD).is_file():
        _cargar_desde_bd()

    if not lista_maquina:
        print("\nNo hay máquinas cargadas para modificar.")
        return

    # 1. Seleccionar máquina
    print("\nMáquinas disponibles:")
    for i, m in enumerate(lista_maquina, start=1):
        fila_info = f" (fila {_filas_bd[i - 1]})" if i - 1 < len(_filas_bd) else ""
        print(f"  {i}. {m.nom}{fila_info}")
    print("  0. Cancelar")

    while True:
        try:
            idx = int(input("\nSelecciona el número de la máquina a modificar (0 para cancelar): "))
        except ValueError:
            print("Error: introduce un número entero.")
            continue

        if idx == 0:
            print("Modificación cancelada.")
            return
        if 1 <= idx <= len(lista_maquina):
            break
        print(f"Error: elige un número entre 0 y {len(lista_maquina)}.")

    if idx - 1 >= len(_filas_bd):
        print("Error: esta máquina no tiene fila asociada en la base de datos.")
        return

    maquina = lista_maquina[idx - 1]
    fila_excel = _filas_bd[idx - 1]
    original = _maquina_a_fila(maquina)
    modificado = False

    # 2. Modificar uno o varios campos de la máquina elegida
    while True:
        _imprimir_maquina(idx, maquina, numerado=True)
        print("  0. Terminar edición de esta máquina")

        try:
            campo = int(input("\n¿Qué dato quieres modificar? (0-11): "))
        except ValueError:
            print("Error: introduce un número entero entre 0 y 11.")
            continue

        match campo:
            case 0:
                if modificado:
                    if not _actualizar_fila_bd(fila_excel, maquina):
                        _aplicar_fila_a_maquina(maquina, original)
                        print("Cambios revertidos en memoria para mantener la coincidencia con el Excel.")
                else:
                    print("No se realizaron cambios.")
                print(f"Edición de '{maquina.nom}' finalizada.")
                break
            case 1:
                nuevo_nombre = input(f"Nuevo nombre (actual: {maquina.nom}): ").strip()
                if not nuevo_nombre:
                    print("Error: el nombre no puede estar vacío.")
                else:
                    maquina.nom = nuevo_nombre
                    modificado = True
                    print("Dato actualizado.")
            case 2:
                maquina.potencia.arranque = _pedir_numero("Potencia arranque", maquina.potencia.arranque)
                modificado = True
                print("Dato actualizado.")
            case 3:
                maquina.potencia.media = _pedir_numero("Potencia media", maquina.potencia.media)
                modificado = True
                print("Dato actualizado.")
            case 4:
                maquina.potencia.maxima = _pedir_numero("Potencia máxima", maquina.potencia.maxima)
                modificado = True
                print("Dato actualizado.")
            case 5:
                maquina.potencia.acabado = _pedir_numero("Potencia acabado", maquina.potencia.acabado)
                modificado = True
                print("Dato actualizado.")
            case 6:
                maquina.tiempo.arranque = _pedir_numero("Tiempo arranque", maquina.tiempo.arranque)
                modificado = True
                print("Dato actualizado.")
            case 7:
                maquina.tiempo.medio = _pedir_numero("Tiempo medio", maquina.tiempo.medio)
                modificado = True
                print("Dato actualizado.")
            case 8:
                maquina.tiempo.maximo = _pedir_numero("Tiempo máximo", maquina.tiempo.maximo)
                modificado = True
                print("Dato actualizado.")
            case 9:
                maquina.tiempo.acabado = _pedir_numero("Tiempo acabado", maquina.tiempo.acabado)
                modificado = True
                print("Dato actualizado.")
            case 10:
                maquina.voltaje_alimentacion = _pedir_numero("Voltaje alimentación", maquina.voltaje_alimentacion)
                modificado = True
                print("Dato actualizado.")
            case 11:
                nuevo_coef = _pedir_numero("Coeficiente", maquina.coeficiente)
                if nuevo_coef > 1:
                    print("Aviso: el coeficiente suele estar entre 0 y 1, pero se ha guardado el valor indicado.")
                maquina.coeficiente = nuevo_coef
                modificado = True
                print("Dato actualizado.")
            case _:
                print("Opción no válida. Introduce un número del 0 al 11.")


# Alias para mantener compatibilidad con dados.correcion() en body.py
correcion = editar