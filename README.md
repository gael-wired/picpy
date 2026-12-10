# PicPy

**_Desarrollado por Gael González Méndez_**

_Para la materia de Procesamiento de Imágenes Digitales - FI UAEMéx_

PicPy es una aplicación de escritorio desarrollada en Python para trabajar con imágenes y dar forma a tus propios collages.

## Descarga

El código es de libre acceso en el enlace siguiente:
[https://github.com/gael-wired/picpy](https://github.com/gael-wired/picpy)

```bash
git clone https://github.com/gael-wired/picpy.git
```

## Ejecución

Picpy se construyó utilizando UV como gestor de proyecto y dependencias. Su ejecución se hace a través un simple comando desde la raíz del proyecto:

```bash
uv run picpy
```

## Descripción general

Picpy permite cargar, editar, transformar y guardar imágenes, así como su administración para guardarlas en collages a través de plantillas personalizables.

## Funcionamiento general

### Casos de uso

```mermaid
usecase-beta
direction TB

actor Usuario

systemBoundary PicPy
  Cargar("Cargar imagen#40;es#41;")
  Operaciones("Edición de imágenes mediante operaciones")
  Filtros("Edición de imágenes mediante filtros")
  Collage("Composición de imágenes mediante collages")
  Guardar("Guardar resultado")
end

Usuario --> Cargar
Usuario --> Operaciones
Usuario --> Filtros
Usuario --> Collage
Usuario --> Guardar

```

### Diagrama de secuencia

```mermaid
    sequenceDiagram

    actor Usuario
    participant Vista as Vista
    participant Controlador as Controlador
    participant Modelo as Modelo

    Usuario ->> Vista: Importa imagen
    Vista ->> Controlador: Solicita cargar la imagen
    Controlador ->> Modelo: Carga la imagen en memoria

    loop Diseño de imágenes y collage
        Usuario ->> Vista: Aplica operación, filtro o plantilla
        Vista ->> Controlador: Notifica la operación solicitada
        Controlador ->> Modelo: Realiza la operación
    end

    Usuario ->> Vista: Solicita guardar la imagen
    Vista ->> Controlador: Llama a la función para guardar imagen
    Controlador ->> Modelo: Guarda la imagen

```

### Diagrama de clases

```mermaid
classDiagram
    direction LR

    class ImageModel {
        -history
        -originalImage
        -listeners
        -imageMetadata
        +loadImage()
        +applyOperation()
        +undo()
        +save()
    }

    class ImageMetadata {
        +name
        +path
        +size
    }

    class CollageModel {
        -layout
        -images
        -style
        -canvas
        +compose()
        +getCanvasAsTk()
    }

    class CollageStyle {
        -collageSize
        -collagePadding
        -imagePadding
        -backgroundColor
    }

    class Color {
        -red
        -green
        -blue
        +getRgb()
    }

    class Node {
    }

    class Cell

    class Split {
        -axis
        -children
        -weights
    }

    ImageModel *-- "1" ImageMetadata : posee
    CollageModel *-- "1" CollageStyle : configura
    CollageModel *-- "1" Node : estructura
    CollageModel "1" o-- "0..*" ImageModel : agrupa
    CollageStyle *-- "1" Color : define

    Node <|-- Cell
    Node <|-- Split
    Split "1" o-- "0..*" Node : divide
```

### Herramientas utilizadas

- **Python 3:** Lenguaje base del sistema.
- **uv:** Gestión del entorno virtual, paquetes y dependencias del proyecto.
- **Loguru:** Registro estructurado de eventos, depuración y bitácora de ejecución.
- **NumPy:** Manipulación matricial eficiente de arreglos de píxeles y operaciones matemáticas de punto flotante.
- **Pillow (PIL):** Decodificación, conversión de formatos y exportación de archivos de imagen.
- **Matplotlib:** Cálculo y renderizado gráfico de los histogramas de intensidad de color.
- **ttkbootstrap:** Modernización visual y estilizado de los componentes nativos de Tkinter.
- **tkinter-icons:** Provisión de iconografía vectorial integrada para las barras de herramientas y controles.

### Funciones implementadas

#### Operaciones de imagen

| Categoría                      | Funciones                                                                |
| ------------------------------ | ------------------------------------------------------------------------ |
| Categoría                      | Operaciones                                                              |
| Historial                      | Deshacer                                                                 |
| Análisis                       | Mostrar histograma , Ecualizar histograma                                |
| Brillo y contraste             | Aumentar brillo , Modificar contraste                                    |
| Transformaciones de intensidad | Logarítmica , Potencia , Exponencial , Invertir colores                  |
| Geometría                      | Rotar 90° a la derecha , Voltear horizontalmente , Voltear verticalmente |
| Color                          | Escala de grises , Luminancia a temperatura , Falso RGB por umbrales     |
| Ruido                          | Añadir ruido                                                             |

#### Filtros de imagen

| Categoría | Funciones                                                    |
| --------- | ------------------------------------------------------------ |
| Enfoque   | Afilado de bordes , Afilado por diferencia gaussiana         |
| Suavizado | Difuminado gaussiano , Difuminado lineal , Filtro de mediana |
| Detección | Detección de bordes                                          |

#### Operaciones de collage

1. Cambiar color de fondo
2. Cambiar espaciado entre imágenes
3. Cambiar margen del collage
4. Cambiar tamaño del collage

## Galería

### Edición de imágenes

![Vista de edición](images/edit_view.png)

![Ejemplo de edición](images/edit_view_example.png)

### Collages

![Vista de collage](images/collage_view.png)

![Ejemplo de collage](images/collage_view_example.png)

---
