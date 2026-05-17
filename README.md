# Iterador de Nombre de Imágenes

Herramienta de escritorio para renombrar lotes de imágenes de forma automática y ordenada. Escanea una carpeta, ordena las imágenes por fecha de creación y las renombra secuencialmente como `imagen_1.jpg`, `imagen_2.jpg`, etc., convirtiendo cualquier formato compatible (PNG, WEBP, JPEG) a JPG en el proceso.

---

## Tabla de contenidos

- [Descripción general](#descripción-general)
- [Tecnologías utilizadas](#tecnologías-utilizadas)
- [Requisitos previos](#requisitos-previos)
- [Instalación y ejecución](#instalación-y-ejecución)
- [Cómo usar la aplicación](#cómo-usar-la-aplicación)
- [Comportamiento del renombrado](#comportamiento-del-renombrado)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Autor](#autor)

---

## Descripción general

El Iterador de Nombre de Imágenes resuelve un problema común en proyectos web y de e-commerce: mantener un conjunto de imágenes con nombres limpios, secuenciales y predecibles. En lugar de gestionar manualmente archivos con nombres arbitrarios, la herramienta automatiza el proceso completo con una interfaz gráfica intuitiva.

El flujo es simple: el usuario selecciona una carpeta, previsualiza cómo quedarán los nombres antes de confirmar, y ejecuta el renombrado con un solo clic. La aplicación procesa las imágenes en un hilo separado para mantener la interfaz responsiva durante operaciones con grandes lotes.

---

## Tecnologías utilizadas

| Tecnología | Propósito |
|---|---|
| Python 3 | Lenguaje base de la aplicación |
| Tkinter | Framework de interfaz gráfica de escritorio (incluido en Python) |
| ttk (Themed Tk) | Widgets estilizados con tema `clam` |
| Pillow (PIL) | Apertura, redimensionado, conversión y previsualización de imágenes |
| threading | Procesamiento en segundo plano para no bloquear la UI |
| os | Operaciones del sistema de archivos (listar, renombrar, eliminar) |

---

## Requisitos previos

- Python 3.8 o superior
- pip

Verificar la instalación:

```bash
python --version
pip --version
```

Tkinter viene incluido con Python en Windows y macOS. En Linux puede requerir instalación adicional:

```bash
sudo apt-get install python3-tk
```

---

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/Walter-Duchi/Iterador-Nombre-Imagenes.git
cd Iterador-Nombre-Imagenes
```

### 2. Instalar dependencias

La única dependencia externa es Pillow:

```bash
pip install Pillow
```

### 3. Ejecutar la aplicación

```bash
python iteradorNombreImagenes.py
```

La ventana de la aplicación se abrirá inmediatamente.

### Ejecución directa (sin clonar)

Si solo querés usar la herramienta sin gestionar un repositorio, podés descargar el archivo `iteradorNombreImagenes.py`, instalar Pillow y ejecutarlo directamente:

```bash
pip install Pillow
python iteradorNombreImagenes.py
```

---

## Cómo usar la aplicación

1. **Seleccionar carpeta**: hacer clic en el botón "Seleccionar" y elegir la carpeta que contiene las imágenes a renombrar.

2. **Revisar la lista**: la tabla central muestra el nombre actual de cada imagen junto al nuevo nombre propuesto, ordenados por fecha de creación. La columna izquierda es el nombre original; la derecha es el nombre final que tendrá cada archivo.

3. **Previsualizar**: hacer clic en cualquier fila de la tabla para ver una miniatura de la imagen correspondiente en el panel derecho.

4. **Renombrar**: hacer clic en "Renombrar Imágenes". Se mostrará un diálogo de confirmación indicando cuántos archivos se van a procesar. Al confirmar, la barra de progreso muestra el avance en tiempo real.

5. **Resultado**: al finalizar, la lista se actualiza automáticamente mostrando los nuevos nombres. Si algún archivo no pudo procesarse, se muestra un reporte de errores.

---

## Comportamiento del renombrado

- **Orden**: las imágenes se ordenan por fecha de creación del archivo (`ctime`) de forma ascendente antes de asignar los números.
- **Numeración**: los archivos se nombran `imagen_1.jpg`, `imagen_2.jpg`, ... `imagen_N.jpg`.
- **Conversión de formato**: los archivos `.png` y `.webp` se convierten a `.jpg` automáticamente (se elimina el archivo original y se guarda el nuevo en formato RGB JPEG). Los archivos `.jpg` y `.jpeg` se renombran directamente sin recodificación.
- **Formatos soportados**: `.jpg`, `.jpeg`, `.png`, `.webp`.
- **Procesamiento en segundo plano**: el renombrado corre en un hilo separado (`threading.Thread`) para que la interfaz no se congele durante lotes grandes.

---

## Estructura del proyecto

```
Iterador-Nombre-Imagenes/
└── iteradorNombreImagenes.py    # Aplicación completa en un único archivo
```

El proyecto es intencionalmente minimalista: toda la lógica (UI, escaneo, previsualización y renombrado) está contenida en un único script autocontenido, lo que facilita su distribución y uso sin dependencias de estructura.

---

## Preguntas frecuentes

**¿Qué pasa si ya existe un archivo con el nombre `imagen_1.jpg` en la carpeta?**
Si el archivo destino ya existe, el sistema operativo lanzará un error que será capturado y reportado al finalizar el proceso. El resto de las imágenes continúan procesándose. Se recomienda trabajar con carpetas que no tengan archivos con el patrón `imagen_N.jpg` previamente.

**¿Las imágenes originales se pierden al convertir de PNG o WEBP a JPG?**
Sí, el archivo original se elimina tras guardar la versión convertida en JPG. Si necesitás conservar los originales, hacé una copia de la carpeta antes de ejecutar la herramienta.

**¿Por qué se usa fecha de creación (`ctime`) y no fecha de modificación (`mtime`) para ordenar?**
La fecha de creación refleja mejor el orden en que los archivos llegaron a la carpeta, que suele coincidir con el orden en que fueron tomadas las fotos o descargadas. La fecha de modificación puede alterarse al editar los archivos.

**¿La herramienta procesa subcarpetas?**
No. Solo procesa los archivos directamente en la carpeta seleccionada, sin entrar en subdirectorios.

**¿Funciona en macOS y Linux?**
Sí. Python, Tkinter y Pillow son multiplataforma. En Linux, asegurate de tener `python3-tk` instalado (ver sección de requisitos previos).

**¿Hay un límite de imágenes que se pueden procesar?**
No hay límite impuesto por la aplicación. El rendimiento depende del hardware. Para lotes muy grandes (miles de imágenes de alta resolución), la previsualización de miniaturas puede consumir más memoria.

---

## Autor

**Walter Alejandro Duchi Rivera**

Desarrollador Full Stack con experiencia en React, .NET y arquitecturas orientadas a eventos con WebSockets.

- GitHub: [@WalterDuchi](https://github.com/Walter-Duchi)
- LinkedIn: [linkedin.com/in/walter-duchi](https://www.linkedin.com/in/walter-duchi/)
- Portafolio Profesional: [Walter Duchi](https://portafolio-theta-ten-87.vercel.app/)
- Correo: [waltduchi@gmail.com](mailto:waltduchi@gmail.com)
- WhatsApp: [+593 993 516 268](https://wa.me/593993516268)

---

*Proyecto desarrollado como parte del portafolio profesional.*
