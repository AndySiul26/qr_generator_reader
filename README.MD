# 🔍 Aplicación Completa de Códigos QR

Una aplicación de escritorio desarrollada en Python que permite leer, generar y personalizar códigos QR con una interfaz gráfica moderna e intuitiva.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen.svg)

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Capturas de Pantalla](#-capturas-de-pantalla)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Dependencias](#-dependencias)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Contribución](#-contribución)
- [Licencia](#-licencia)

## ✨ Características

### 🔍 **Lectura de Códigos QR**
- **Carga de imágenes**: Soporta múltiples formatos (PNG, JPG, JPEG, GIF, BMP)
- **Escaneo en tiempo real**: Utiliza la cámara web para detectar QR automáticamente
- **Decodificación múltiple**: Puede leer varios códigos QR de una sola imagen
- **Visualización clara**: Muestra el contenido decodificado en un área de texto con scroll

### 🏗️ **Generación de Códigos QR**
- **Generación automática**: Crea QR instantáneamente al escribir texto
- **Configuración personalizable**:
  - Tamaño ajustable (5-20)
  - Borde personalizable (1-10)
  - Nivel de corrección de errores optimizado
- **Vista previa en tiempo real**: Muestra el resultado inmediatamente
- **Exportación**: Guarda en formatos PNG, JPG y más

### 📌 **QR con Logo Personalizado**
- **Logos desde archivo**: Carga cualquier imagen como logo
- **Galería integrada**: Usa imágenes de la galería como logos
- **Dimensionamiento automático**: El logo se ajusta perfectamente al QR
- **Preview del logo**: Vista previa del logo seleccionado
- **Posicionamiento centrado**: Logo perfectamente centrado en el código

### 🖼️ **Galería de Imágenes**
- **Gestión de imágenes**: Agrega, visualiza y organiza imágenes
- **Reutilización fácil**: Usa las mismas imágenes para múltiples QR
- **Interfaz con scroll**: Maneja múltiples imágenes cómodamente
- **Integración completa**: Conexión directa con el generador de QR

## 📸 Capturas de Pantalla

```
┌─────────────────────────────────────────────────────────────┐
│  🔍 Aplicación de Códigos QR 🔍                            │
├─────────────────────────────────────────────────────────────┤
│  📖 Leer QR  │  🏗️ Generar QR  │  🖼️ Galería              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [📁 Cargar Imagen] [📷 Usar Cámara]                       │
│                                                             │
│  ┌─────────────────┐  ┌─────────────────────────────────┐   │
│  │                 │  │  Contenido del QR:              │   │
│  │   Imagen/Cámara │  │                                 │   │
│  │                 │  │  Texto decodificado aquí...    │   │
│  │                 │  │                                 │   │
│  └─────────────────┘  └─────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Instalación

### Prerrequisitos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)
- Cámara web (opcional, para escaneo en tiempo real)

### Pasos de instalación

1. **Clona el repositorio**:
```bash
git clone https://github.com/tu-usuario/qr-app.git
cd qr-app
```

2. **Instala las dependencias**:
```bash
pip install -r requirements.txt
```

O instala manualmente:
```bash
pip install qrcode[pil] opencv-python pyzbar pillow
```

3. **Ejecuta la aplicación**:
```bash
python qr_app.py
```

### Instalación en diferentes sistemas operativos

#### 🪟 Windows
```bash
# Instalar Python desde python.org
pip install qrcode[pil] opencv-python pyzbar pillow
python qr_app.py
```

#### 🐧 Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3-pip python3-tk
pip3 install qrcode[pil] opencv-python pyzbar pillow
python3 qr_app.py
```

#### 🍎 macOS
```bash
# Instalar usando Homebrew
brew install python-tk
pip3 install qrcode[pil] opencv-python pyzbar pillow
python3 qr_app.py
```

## 📚 Uso

### 1. **Lectura de Códigos QR**

#### Desde archivo:
1. Ve a la pestaña "📖 Leer QR"
2. Haz clic en "📁 Cargar Imagen"
3. Selecciona una imagen que contenga un código QR
4. El contenido aparecerá automáticamente en el área de texto

#### Desde cámara:
1. Haz clic en "📷 Usar Cámara"
2. Permite el acceso a la cámara
3. Apunta la cámara hacia un código QR
4. La decodificación se realiza en tiempo real

### 2. **Generación de Códigos QR**

#### Básico:
1. Ve a la pestaña "🏗️ Generar QR"
2. Escribe el texto en el área de entrada
3. El QR se genera automáticamente
4. Usa "💾 Guardar QR" para exportar

#### Con configuración personalizada:
1. Ajusta el **Tamaño** (5-20) según tus necesidades
2. Modifica el **Borde** (1-10) para más o menos margen
3. El QR se actualiza automáticamente

#### Con logo personalizado:
1. **Opción 1 - Archivo directo**:
   - Haz clic en "📁 Logo"
   - Selecciona tu imagen de logo
   
2. **Opción 2 - Desde galería**:
   - Ve primero a "🖼️ Galería" y agrega imágenes
   - En "🏗️ Generar QR", haz clic en "🖼️ Galería"
   - Selecciona la imagen deseada

3. **Quitar logo**:
   - Haz clic en "❌ Quitar" para generar QR sin logo

### 3. **Gestión de Galería**

1. Ve a la pestaña "🖼️ Galería"
2. Haz clic en "📁 Agregar Imagen" para cargar imágenes
3. Cada imagen mostrará un botón "📌 Usar como Logo"
4. Usa "🗑️ Limpiar Galería" para remover todas las imágenes

## 📦 Dependencias

| Librería | Versión | Propósito |
|----------|---------|-----------|
| `qrcode[pil]` | ≥7.0 | Generación de códigos QR |
| `opencv-python` | ≥4.5.0 | Procesamiento de imágenes y cámara |
| `pyzbar` | ≥0.1.8 | Decodificación de códigos QR/barras |
| `Pillow` | ≥8.0.0 | Manipulación de imágenes |
| `tkinter` | Incluido | Interfaz gráfica (incluido con Python) |

### Archivo requirements.txt
```
qrcode[pil]>=7.0.0
opencv-python>=4.5.0
pyzbar>=0.1.8
Pillow>=8.0.0
```

## 🏗️ Estructura del Proyecto

```
qr-app/
│
├── qr_app.py              # Archivo principal de la aplicación
├── requirements.txt       # Dependencias del proyecto
├── README.md             # Este archivo
├── LICENSE              # Licencia del proyecto
│
├── docs/                # Documentación adicional
│   ├── screenshots/     # Capturas de pantalla
│   └── user_guide.md   # Guía de usuario detallada
│
├── examples/           # Ejemplos de uso
│   ├── sample_qr.png  # QR de ejemplo
│   └── sample_logo.png # Logo de ejemplo
│
└── tests/             # Pruebas unitarias
    ├── test_qr_reader.py
    ├── test_qr_generator.py
    └── test_gallery.py
```

## 🔧 Características Técnicas

### Formatos soportados:
- **Entrada**: PNG, JPG, JPEG, GIF, BMP
- **Salida**: PNG, JPG, JPEG
- **Cámara**: Cualquier cámara web compatible con OpenCV

### Especificaciones del QR:
- **Niveles de error**: L, M, Q, H (se usa H para QR con logo)
- **Versiones**: 1-40 (ajuste automático)
- **Codificación**: UTF-8
- **Tamaño máximo de datos**: ~4,296 caracteres (alfanuméricos)

### Rendimiento:
- **Generación de QR**: < 1 segundo
- **Lectura desde archivo**: < 2 segundos
- **Detección en cámara**: Tiempo real (~30 FPS)
- **Memoria**: < 100MB en uso normal

## 🐛 Solución de Problemas

### Problemas comunes:

#### ❌ Error: "No se pudo acceder a la cámara"
**Solución**: 
- Verifica que la cámara no esté siendo usada por otra aplicación
- En Linux, asegúrate de tener permisos para `/dev/video0`
- Reinstala opencv-python: `pip uninstall opencv-python && pip install opencv-python`

#### ❌ Error: "No se encontraron códigos QR"
**Solución**:
- Verifica que la imagen tenga buena resolución y contraste
- Asegúrate de que el QR no esté dañado o distorsionado
- Prueba con diferentes ángulos o iluminación

#### ❌ Error de importación de módulos
**Solución**:
```bash
pip install --upgrade qrcode[pil] opencv-python pyzbar pillow
```

#### ❌ El logo no se muestra correctamente
**Solución**:
- Usa imágenes con fondo transparente (PNG)
- Verifica que el logo no sea demasiado grande
- Prueba con imágenes más simples y con buen contraste

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Si quieres contribuir:

1. **Fork** el proyecto
2. Crea una **rama** para tu función (`git checkout -b feature/NuevaFuncion`)
3. **Commit** tus cambios (`git commit -m 'Agrega nueva función'`)
4. **Push** a la rama (`git push origin feature/NuevaFuncion`)
5. Abre un **Pull Request**

### Áreas de contribución:
- 🐛 Corrección de bugs
- ✨ Nuevas características
- 📚 Mejora de documentación
- 🧪 Pruebas unitarias
- 🎨 Mejoras de UI/UX
- 🌍 Internacionalización

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

```
MIT License

Copyright (c) 2024 [Tu Nombre]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 👨‍💻 Autor

**Tu Nombre** - [tu-email@ejemplo.com](mailto:tu-email@ejemplo.com)

Proyecto: [https://github.com/tu-usuario/qr-app](https://github.com/tu-usuario/qr-app)

## 🙏 Agradecimientos

- [python-qrcode](https://github.com/lincolnloop/python-qrcode) - Librería para generación de QR
- [OpenCV](https://opencv.org/) - Procesamiento de imágenes
- [pyzbar](https://github.com/NaturalHistoryMuseum/pyzbar) - Decodificación de códigos de barras
- [Pillow](https://pillow.readthedocs.io/) - Manipulación de imágenes en Python

---

⭐ **¡Si te gusta este proyecto, dale una estrella en GitHub!** ⭐