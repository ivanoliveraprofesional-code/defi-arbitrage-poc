import sys
import subprocess
import argparse

def run_tests():
    """Ejecuta la suite de pruebas."""
    print("[INFO] Ejecutando pruebas unitarias y de integracion...")
    result = subprocess.call([sys.executable, "-m", "unittest", "discover", "tests"])
    
    if result == 0:
        print("[OK] Todas las pruebas finalizaron exitosamente.")
    else:
        print("[ERROR] Fallaron algunas pruebas. Por favor revise los logs anteriores.")
    return result

def run_bot():
    """Ejecuta el bot principal."""
    print("[INFO] Iniciando Bot de Arbitraje...")
    try:
        subprocess.call([sys.executable, "-m", "src.main"])
    except KeyboardInterrupt:
        print("\n[INFO] Proceso detenido manualmente por el usuario.")

def run_all():
    """Ejecuta los tests primero, y si pasan, inicia el bot."""
    print("[INFO] Modo CI/CD: Validando codigo antes de ejecutar...")
    if run_tests() == 0:
        print("[INFO] Validacion exitosa. Procediendo al inicio del sistema...")
        run_bot()
    else:
        print("[ERROR] Ejecucion abortada debido a fallos en las pruebas.")

def clean():
    """Limpia archivos temporales (__pycache__)."""
    print("[INFO] Eliminando archivos temporales del sistema...")
    if sys.platform == "win32":
        subprocess.call("del /S /Q *.pyc", shell=True)
        subprocess.call("for /d /r . %d in (__pycache__) do @if exist \"%d\" rd /s /q \"%d\"", shell=True)
    else:
        subprocess.call("find . -type d -name __pycache__ -exec rm -r {} +", shell=True)
    print("[OK] Limpieza completada.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Script de Gestion del Bot de Arbitraje")
    parser.add_argument("command", choices=["test", "start", "ci", "clean"], help="Comando a ejecutar")
    
    args = parser.parse_args()
    
    if args.command == "test":
        run_tests()
    elif args.command == "start":
        run_bot()
    elif args.command == "ci":
        run_all()
    elif args.command == "clean":
        clean()