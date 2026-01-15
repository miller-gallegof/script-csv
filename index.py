import csv
from urllib.parse import urlparse
import re

# Configuración
CSV_FILE = './files/redirects.csv'  # Nombre de tu archivo CSV
OUTPUT_FILE = 'output/redirects.ts'

def extract_path(url, prefix = None):
    if not url:
        return ""
    
    # Si ya es un path (empieza con /), lo retorna
    if url.startswith('/'):
        if not url.endswith('/'):
            url += '/'
        return url
    
    # Si es una URL completa, extrae el path
    parsed = urlparse(url)
    path = parsed.path
    
    # Asegura que termine con /
    if path and not path.endswith('/'):
        path += '/'
    
    # Asegura que empiece con /
    if path and not path.startswith('/'):
        path = '/' + path
        
    if prefix:
        path = path.removeprefix(prefix)
    
    return path if path else '/'

def read_csv_redirects():
    """Lee el CSV y genera la lista de redirects"""
    redirects = []
    
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            # Lee el CSV (sin headers por defecto)
            csv_reader = csv.reader(f, delimiter=';')
            
            for i, row in enumerate(csv_reader, start=1):
                # Salta filas vacías
                if not row or len(row) < 2:
                    print(f"Fila {i}: Datos incompletos, saltando...")
                    continue
                
                source_url = row[0].strip()
                destination_url = row[1].strip()
                
                # Valida que ambas URLs existan
                if not source_url or not destination_url:
                    print(f"Fila {i}: URLs vacías, saltando...")
                    continue
                
                # Extrae los paths
                source = extract_path(source_url)
                destination = extract_path(destination_url, "/ec")
                
                # Solo agrega si son diferentes
                if source != destination:
                    redirects.append({
                        'source': source,
                        'destination': destination,
                        'permanent': True
                    })
                else:
                    print(f"✗ Fila {i}: Paths iguales ({source}), saltando...")
        
        return redirects
        
    except FileNotFoundError:
        print(f"✗ Error: No se encontró el archivo '{CSV_FILE}'")
        print("Asegúrate de que el CSV esté en la misma carpeta que el script.")
        return []
    except Exception as e:
        print(f"✗ Error al leer el CSV: {e}")
        return []

def generate_redirects_code(redirects):
    """Genera el código TypeScript para los redirects"""
    if not redirects:
        return ""
    
    lines = []
    for redirect in redirects:
        lines.append("\t\t{")
        lines.append(f"\t\t\tsource: '{redirect['source']}',")
        lines.append(f"\t\t\tdestination: '{redirect['destination']}',")
        lines.append(f"\t\t\tpermanent: {str(redirect['permanent']).lower()},")
        lines.append("\t\t},")
    
    return '\n'.join(lines)

def preview_redirects(redirects):
    """Muestra una vista previa de los redirects"""
    print("\n" + "="*60)
    print("VISTA PREVIA DE REDIRECTS")
    print("="*60)
    
    for i, redirect in enumerate(redirects[:5], start=1):  # Muestra los primeros 5
        print(f"\n{i}. Source: {redirect['source']}")
        print(f"   Destination: {redirect['destination']}")
        print(f"   Permanent: {redirect['permanent']}")
    
    if len(redirects) > 5:
        print(f"\n... y {len(redirects) - 5} más")
    
    print("\n" + "="*60)
    
def generate_redirects_code(redirects):
    """Genera el código TypeScript para los redirects"""
    if not redirects:
        return ""
    
    lines = []
    for redirect in redirects:
        lines.append("\t\t{")
        lines.append(f"\t\t\tsource: '{redirect['source']}',")
        lines.append(f"\t\t\tdestination: '{redirect['destination']}',")
        lines.append(f"\t\t\tpermanent: {str(redirect['permanent']).lower()},")
        lines.append("\t\t},")
    
    return '\n'.join(lines)

def create_redirects_file(redirects_code):
    """Crea un nuevo archivo TypeScript con los redirects"""
    try:
        # Crea el contenido completo del archivo
        file_content = f"""
            const redirects = [
                {redirects_code}
            ];
        """
        
        # Escribe el archivo
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write(file_content)
        
        print(f"\n✓ Archivo creado exitosamente: {OUTPUT_FILE}")
        return True
        
    except Exception as e:
        print(f"\n✗ Error al crear el archivo: {e}")
        return False

def main():
    print("="*60)
    print("  GENERADOR DE REDIRECTS DESDE CSV")
    print("="*60)
    print()
    
    # Lee los redirects del CSV
    print("Leyendo archivo CSV...\n")
    redirects = read_csv_redirects()
    
    if not redirects:
        print("\n✗ No se encontraron redirects válidos para agregar.")
        return
    
    print(f"\n{'='*60}")
    print(f"  Total de redirects válidos: {len(redirects)}")
    print(f"{'='*60}")
    
    # Muestra vista previa
    # preview_redirects(redirects)
    
    # Genera el código
    print("\nGenerando código TypeScript...")
    redirects_code = generate_redirects_code(redirects)
    
    if create_redirects_file(redirects_code):
        print("\n✅ ¡Proceso completado exitosamente!")
    else:
        print("\n❌ Hubo un error al crear el archivo")
    
    # Actualiza el archivo
    # print("Actualizando archivo...")
    # update_redirects_file(redirects_code)
    
    # print("\n✅ ¡Proceso completado exitosamente!")

if __name__ == "__main__":
    main()