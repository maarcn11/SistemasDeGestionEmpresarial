import math
from datetime import datetime, date

NULOS = {"", "n/a", "na", "null", "none", "-", "?", "nan"}
PAISES = {"ES", "FR", "PT", "IT", "AL", "BE", "UK"}
FORMATOS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%y"]


def limpiar_numero(texto):
    """Convierte '1.234,56 €' en 1234.56; devuelve None si no se puede."""
    if texto is None:
        return None
    t = str(texto).replace("€", "").replace("EUR", "").strip().lower()
    if t in NULOS:
        return None
    if "." in t and "," in t:
        t = t.replace(".", "").replace(",", ".")
    elif "," in t:
        t = t.replace(",", ".")
    try:
        valor = float(t)
    except ValueError:
        return None
    return valor if math.isfinite(valor) else None


def limpiar_texto(texto):
    """Quita espacios y unifica mayúsculas; vacío -> None."""
    if texto is None:
        return None
    t = " ".join(str(texto).strip().split())
    if not t or t.lower() in NULOS:
        return None
    return t.title()


def parsear_fecha_y_formato(texto):
    """Devuelve (date, formato) o (None, None)."""
    if texto is None:
        return None, None
    t = str(texto).strip()
    if not t or t.lower() in NULOS:
        return None, None
    for formato in FORMATOS:
        try:
            return datetime.strptime(t, formato).date(), formato
        except ValueError:
            pass
    return None, None


def parsear_fecha(texto):
    """Devuelve un objeto date o None."""
    fecha, _ = parsear_fecha_y_formato(texto)
    return fecha


def parsear_decimal(texto):
    n = limpiar_numero(texto)
    return float(n) if n is not None and math.isfinite(n) else None


def parsear_entero(texto):
    n = limpiar_numero(texto)
    if n is None:
        return None
    valor = float(n)
    if not math.isfinite(valor) or not valor.is_integer():
        return None
    return int(valor)


def limpiar_cantidad(texto):
    cantidad = parsear_entero(texto)
    return cantidad if cantidad is not None and cantidad > 0 else None


def limpiar_fecha(texto):
    return parsear_fecha_y_formato(texto)[0]