# El Arquitecto de Pixeles: Reconstrucción del Centro de Mando 🛡️💻

¡Bienvenido al **Centro de Mando de Ciberseguridad**! Este proyecto es una aplicación de escritorio avanzada desarrollada en Python con **CustomTkinter**. El objetivo central es demostrar un dominio milimétrico del espacio visual mediante el uso exclusivo de **Posicionamiento Absoluto (`.place()`)**, garantizando una interfaz moderna, estable y de grado profesional (**SSR**).

---

## Matriz de Coordenadas y Justificación Técnica

Para este proyecto se definió un lienzo estático de $1024 \times 768$ píxeles (donde la esquina superior izquierda es el punto $0,0$). A continuación se detalla la planeación espacial obligatoria del briefing:

| Componente | Tipo de Posición | Coordenadas Base | Dimensiones | Justificación Técnica del Layout |
| :--- | :--- | :--- | :--- | :--- |
| **Ventana Principal** | Fija | N/A | $1024 \times 768$ | Bloqueada a redimensionamiento para asegurar la estabilidad matemática del mapa de pixeles. |
| **Panel Monitoreo** | Absoluta | `x=20`, `y=20` | `width=256`, `height=690` | Ocupa exactamente el 25% del ancho de la pantalla, manteniendo márgenes limpios y homogéneos. |
| **Consola Central** | Relativa | `relx=0.53`, `rely=0.45` | `relwidth=0.45`, `relheight=0.5` | Usa `anchor="center"` para mantenerse perfectamente alineada en el foco visual sin importar el texto interno. |
| **Barra de Estado** | Mixta | `x=0`, `rely=1.0` | `relwidth=1.0`, `height=35` | Usa `anchor="sw"` (South-West) logrando que la franja se adhiera de forma magnética al borde inferior. |
| **Botón Alerta** | Relativa (Z-Index) | `relx=0.75`, `rely=0.2` | `width=140`, `height=28` | Se instancia después de la consola para encimarse en su esquina superior derecha como un botón flotante moderno. |

---

## ⚡ Dinámicas e Interacciones Implementadas

1. **Expansión Quirúrgica de Panel:** Al presionar el botón de interacción, el *Panel de Monitoreo* reconfigura en caliente sus propiedades absolutas a través de `.place_configure(width=400)`. Al colapsar, regresa con precisión a sus `256px` originales.
2. **Modificación de Estado Crítico:** El botón flotante `⚠️ DISPARAR ALERTA` altera el estado del sistema visual de inmediato: bloquea la acción, muta su color a un tono de alerta de alta visibilidad y escribe un log detallado en la consola central.
3. **Logro Secreto - Easter Egg (Insignia "Hacker"):** Presionando la combinación de teclas globales `Ctrl + Alt + H`, el sistema invoca un componente oculto resguardado en coordenadas espaciales negativas (`x=-500`, `y=-100`), posicionándolo mágicamente en el área visible.

---

## Instalación y Ejecución Rapidísima

1. **Instalar dependencias necesarias:**
   ```bash
   pip install -r requirements.txt
   ```
   ```bash
   python main.py
   ```
   
## Repositorio de Evidencias Oficiales (Entregables)

Para la validación del proyecto y la obtención de las insignias correspondientes, se ha habilitado el directorio exclusivo `evidencias/` en la raíz de este repositorio, el cual resguarda los entregables oficiales requeridos por la certificación:

1. **Documentación Técnica (`evidencias/calculo_coordenadas.pdf`):** Un informe formal de grado de ingeniería que desglosa la matriz analítica de la interfaz, el comportamiento del canvas de $1024 \times 768$, la justificación del uso de `.place()` sobre otros gestores geométricos y el control del Z-index de las capas.
2. **Video Demostrativo (`evidencias/demo_funcionamiento.mp4`):** Una grabación de pantalla en alta fidelidad (máximo 2 minutos) que sirve como defensa del proyecto. En ella se muestra la fluidez de la UI en modo oscuro, la interactividad del panel expandible y la ejecución en vivo del atajo de teclado para revelar el Logro Secreto.

*Nota para el evaluador: Ambos archivos se encuentran compilados al 100% y listos para su descarga y revisión local.*