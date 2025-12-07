
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import os

OUTPUT_DIR = "route_a"
PPTX_FILE = f"{OUTPUT_DIR}/Proyecto_Final_Presentacion.pptx"

def create_presentation():
    prs = Presentation()

    # --- Slide 1: Title Slide ---
    slide_layout = prs.slide_layouts[0] # Title Slide
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]

    title.text = "Analítica Predictiva en Entornos de Datos Masivos"
    subtitle.text = "Proyecto Final: Ruta A (Procesamiento Distribuido)\nAlumno: Oscar Pinon"

    # --- Helper to add content slide ---
    def add_slide(header, content, image_path=None):
        slide_layout = prs.slide_layouts[1] # Title and Content
        slide = prs.slides.add_slide(slide_layout)
        title = slide.shapes.title
        title.text = header
        
        body = slide.shapes.placeholders[1]
        tf = body.text_frame
        tf.text = content
        
        if image_path and os.path.exists(image_path):
            img_path = image_path
            # Position image depending on layout. Lets put it bottom right or center
            left = Inches(5.5)
            top = Inches(2.5)
            height = Inches(4.5)
            slide.shapes.add_picture(img_path, left, top, height=height)
            
            # Adjust text width to not overlap
            body.width = Inches(4.5)

    # --- Slide 2: Dataset ---
    add_slide(
        "1. Dataset Utilizado",
        "• Nombre: NYC Taxi Trip Records (Yellow Taxi)\n"
        "• Fuente: NYC TLC (via Anaconda Public Data)\n"
        "• Tamaño: > 32 Millones de registros (2.5 GB procesados)\n"
        "• Justificación: Estándar para Big Data, volumen suficiente para probar escalabilidad distribuida.",
        image_path=f"{OUTPUT_DIR}/GSS_scrennshot.png"
    )

    # --- Slide 3: Arquitectura ---
    add_slide(
        "2. Arquitectura Implementada",
        "• Ingesta: Google Cloud Storage (Data Lake)\n"
        "• Procesamiento: Google Cloud Dataproc (Spark Cluster)\n"
        "• Modelo: PySpark MLlib (Linear Regression)\n"
        "• Output: Métricas de Evaluación (RMSE, R²)",
        image_path=f"{OUTPUT_DIR}/mermaid_diagram.png"
    )

    # --- Slide 4: Desarrollo (PySpark) ---
    add_slide(
        "3. Desarrollo & Código",
        "• Limpieza: Filtrado de valores negativos y nulos.\n"
        "• Features: passenger_count, trip_distance, hour, day_of_week.\n"
        "• Algoritmo: Linear Regression (Supervisado).\n"
        "• Infraestructura: Clusters ephémeros (Auto-scaling tests).",
        image_path=f"{OUTPUT_DIR}/dataproc_screenshot.png"
    )

    # --- Slide 5: Resultados ---
    add_slide(
        "4. Resultados y Comparativa",
        "• Cluster A (2 Workers): 219.75 segundos\n"
        "• Cluster B (3 Workers): 172.29 segundos\n"
        "• RMSE: 9.80 (Consistente en ambos)\n"
        "• Speedup: ~1.27x al añadir 1 nodo (+50% recursos).",
        image_path=f"{OUTPUT_DIR}/execution_time_chart.png"
    )
    
     # --- Slide 6: Analysis ---
    add_slide(
        "5. Análisis de Escalabilidad",
        "• Mejora de Rendimiento: La reducción de tiempo confirma que la tarea es altamente paralelizable.\n"
        "• Eficiencia: No es 100% lineal debido al overhead de comunicación (shuffle) y arranque de contenedores.\n"
        "• Conclusión: Dataproc escala efectivamente para este volumen de datos.",
        image_path=f"{OUTPUT_DIR}/speedup_chart.png"
    )

    # --- Slide 7: Conclusiones ---
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "6. Conclusiones"
    body = slide.shapes.placeholders[1]
    body.text = ("• Abstracción: Dataproc elimina la complejidad de gestión de Hadoop.\n"
                 "• Costos: Modelo de computo efímero ahorra costos vs clusters permanentes.\n"
                 "• Big Data: PySpark es esencial cuando los datos exceden la memoria RAM de una sola máquina.\n"
                 "• Proyecto Completado Exitosamente con Datos Reales.")

    prs.save(PPTX_FILE)
    print(f"Presentation saved to: {PPTX_FILE}")

if __name__ == "__main__":
    create_presentation()
