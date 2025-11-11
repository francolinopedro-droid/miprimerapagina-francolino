import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mi_primera_pagina_francolino.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Django no está instalado. Este archivo es una plantilla.") from exc
    execute_from_command_line(sys.argv)