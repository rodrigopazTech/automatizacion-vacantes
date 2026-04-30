import subprocess
import re

def buscar_vacantes_con_firecrawl(query):
    print(f"Buscando vacantes para: '{query}' usando Firecrawl CLI...\n")
    try:
        # Ejecutar el comando de firecrawl cli (shell=True necesario en Windows para comandos npm)
        result = subprocess.run(
            ["firecrawl", "search", query],
            capture_output=True,
            text=True,
            check=True,
            shell=True,
            encoding='utf-8'
        )
        
        salida = result.stdout
        
        # Procesar el texto de salida (ignorar warnings)
        lineas = salida.split('\n')
        vacantes = []
        
        titulo = ""
        url = ""
        descripcion = ""
        
        for linea in lineas:
            linea = linea.strip()
            
            # Ignorar warnings del CLI
            if linea.startswith("Warning:") or linea == "":
                continue
            
            if linea.startswith("URL:"):
                url = linea.replace("URL: ", "").strip()
            elif titulo and url and not descripcion:
                descripcion = linea
                # Al tener los 3, agregamos y reseteamos
                vacantes.append({
                    "titulo": titulo,
                    "url": url,
                    "descripcion": descripcion
                })
                titulo = ""
                url = ""
                descripcion = ""
            else:
                titulo = linea
                
        return vacantes

    except subprocess.CalledProcessError as e:
        print("Error ejecutando Firecrawl CLI:")
        print(e.stderr)
        return []

def filtrar_vacantes(vacantes):
    vacantes_filtradas = []
    
    for v in vacantes:
        # Extraer números de la descripción para ver si el salario cuadra
        numeros = re.findall(r'\d{2},\d{3}', v['descripcion'])
        
        es_apto = False
        for num in numeros:
            valor = int(num.replace(',', ''))
            if valor >= 30000:
                es_apto = True
                break
                
        # Si menciona 30k o más, o si no logramos parsear pero tiene palabras clave
        if es_apto or "30" in v['descripcion'] or "35" in v['descripcion']:
            vacantes_filtradas.append(v)
            
    return vacantes_filtradas

if __name__ == "__main__":
    query = "java spring boot remoto 30000 site:occ.com.mx"
    vacantes_brutas = buscar_vacantes_con_firecrawl(query)
    
    print(f"Se encontraron {len(vacantes_brutas)} vacantes en total.\n")
    
    vacantes_filtradas = filtrar_vacantes(vacantes_brutas)
    
    print("=== VACANTES FILTRADAS (Rango >= $30,000 MXN) ===\n")
    for idx, v in enumerate(vacantes_filtradas, 1):
        print(f"[{idx}] {v['titulo']}")
        print(f"    URL: {v['url']}")
        print(f"    Detalle: {v['descripcion']}\n")
    
    if not vacantes_filtradas:
        print("No se encontraron vacantes que coincidan exactamente con el filtro de salario en esta búsqueda.")
