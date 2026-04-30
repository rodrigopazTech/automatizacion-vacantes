# Automatización de Búsqueda de Vacantes

Este proyecto consiste en un scraper automatizado diseñado para buscar, filtrar y procesar ofertas de trabajo (enfocado en roles Java Spring Boot) utilizando la tecnología de Firecrawl.

## 🛠️ Herramientas y Skills Utilizados

Para la extracción de información, se hizo uso de:
- **Firecrawl CLI:** Utilizado internamente a través de Python para interactuar con el motor de búsqueda en tiempo real de Firecrawl sin necesidad de programar scrapers complejos desde cero.
- **Python (`subprocess` & `re`):** Se empleó Python como orquestador local para ejecutar la CLI, capturar la salida estándar (stdout), decodificarla y utilizar expresiones regulares para identificar rangos salariales (ej. "30,000", "35,000") dentro de las descripciones.
- **Antigravity (Agente de IA):** Se utilizaron las capacidades del agente (MCP y ejecución de comandos) para escribir el código, depurar errores de codificación en Windows (`shell=True`, `encoding='utf-8'`) y ejecutar pruebas reales en el sistema del usuario.

## 🚀 Pendientes por Implementar (Next Steps)

Para que esta solución pase de ser un script local a un flujo 100% automatizado, falta implementar la capa de Orquestación y Notificación:

1. **Integración con n8n (Orquestador Visual):**
   - **Tarea:** En el archivo `buscar_vacantes.py`, añadir la librería `requests`.
   - **Acción:** Al finalizar el filtrado, hacer un `POST` (Webhook) hacia la URL de n8n enviando el JSON con las vacantes filtradas.
2. **Creación del Workflow en n8n:**
   - **Tarea:** Crear un flujo que inicie con un nodo `Webhook`.
   - **Acción:** Conectar el Webhook a un nodo de mensajería (ej. **Telegram**, **Slack** o **WhatsApp**).
3. **Automatización (Cron Job):**
   - **Tarea:** Ejecutar el script automáticamente.
   - **Acción:** Configurar el programador de tareas de Windows (Task Scheduler) o un Cron job para que ejecute `python buscar_vacantes.py` todos los días a las 8:00 AM.

## 📝 Estructura Actual
- `buscar_vacantes.py`: Script principal en Python que interactúa con Firecrawl, procesa y filtra.
- `Perfil_Profesional.md`: Resumen profesional utilizado como base para definir los criterios de búsqueda salarial y tecnológica.
