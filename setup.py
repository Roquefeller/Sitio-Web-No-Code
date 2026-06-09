#!/usr/bin/env python
"""
Script de configuración inicial del proyecto.
Ejecutar una vez para crear la base de datos y el usuario admin.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ia_project.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from django.core.management import call_command
from django.contrib.auth import get_user_model

print("=" * 50)
print("  CONFIGURACIÓN INICIAL - NeuroMind")
print("=" * 50)

print("\n[1/2] Creando base de datos...")
call_command('migrate', verbosity=0)
print("      ✓ Base de datos creada")

User = get_user_model()
print("\n[2/2] Creando usuario administrador...")
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@neuromind.edu.ar', 'admin123')
    print("      ✓ Usuario creado: admin / admin123")
else:
    print("      ✓ Usuario 'admin' ya existe")

print("\n" + "=" * 50)
print("  ¡Todo listo! Ejecutá:")
print("  python manage.py runserver")
print("  y abrí http://127.0.0.1:8000")
print("=" * 50 + "\n")
