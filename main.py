import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import qrcode
from PIL import Image, ImageTk
import cv2
from pyzbar import pyzbar
import io
import threading
import time

class QRApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplicación de QR - Lector y Generador")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Variables
        self.current_image = None
        self.qr_image = None
        self.camera_active = False
        self.cap = None
        self.selected_logo = None  # Para la imagen seleccionada del QR
        self.gallery_logo_images = []  # Lista de imágenes originales de la galería
        
        self.setup_ui()
        
    def setup_ui(self):
        # Título principal
        title_frame = tk.Frame(self.root, bg='#f0f0f0')
        title_frame.pack(pady=10)
        
        title_label = tk.Label(title_frame, text="🔍 Aplicación de Códigos QR 🔍", 
                              font=('Arial', 20, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        title_label.pack()
        
        # Frame principal con notebook
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Crear notebook para pestañas
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(expand=True, fill='both')
        
        # Pestaña de lectura de QR
        self.create_reader_tab()
        
        # Pestaña de generación de QR
        self.create_generator_tab()
        
        # Pestaña de galería de imágenes
        self.create_gallery_tab()
        
    def create_reader_tab(self):
        # Frame para lectura de QR
        reader_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(reader_frame, text="📖 Leer QR")
        
        # Sección de botones
        button_frame = tk.Frame(reader_frame, bg='white')
        button_frame.pack(pady=20)
        
        # Botones de acción
        tk.Button(button_frame, text="📁 Cargar Imagen", command=self.load_image,
                 bg='#3498db', fg='white', font=('Arial', 12), padx=20).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="📷 Usar Cámara", command=self.toggle_camera,
                 bg='#e74c3c', fg='white', font=('Arial', 12), padx=20).pack(side='left', padx=10)
        
        # Frame para mostrar imagen y resultado
        content_frame = tk.Frame(reader_frame, bg='white')
        content_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Frame izquierdo para imagen
        image_frame = tk.LabelFrame(content_frame, text="Imagen/Cámara", bg='white', font=('Arial', 12, 'bold'))
        image_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        self.image_label = tk.Label(image_frame, text="No hay imagen cargada", 
                                   bg='#ecf0f1', width=40, height=20)
        self.image_label.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Frame derecho para texto
        text_frame = tk.LabelFrame(content_frame, text="Contenido del QR", bg='white', font=('Arial', 12, 'bold'))
        text_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        # Área de texto con scrollbar
        text_container = tk.Frame(text_frame, bg='white')
        text_container.pack(fill='both', expand=True, pady=20, padx=20)
        
        self.result_text = tk.Text(text_container, wrap='word', font=('Arial', 11),
                                  bg='#f8f9fa', fg='#2c3e50')
        scrollbar = tk.Scrollbar(text_container, orient='vertical', command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)
        
        self.result_text.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def create_generator_tab(self):
        # Frame para generación de QR
        generator_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(generator_frame, text="🏗️ Generar QR")
        
        # Frame superior para entrada de texto
        input_frame = tk.LabelFrame(generator_frame, text="Texto para generar QR", 
                                   bg='white', font=('Arial', 12, 'bold'))
        input_frame.pack(fill='x', padx=20, pady=20)
        
        # Área de texto para entrada
        input_container = tk.Frame(input_frame, bg='white')
        input_container.pack(fill='both', expand=True, pady=15, padx=15)
        
        self.input_text = tk.Text(input_container, wrap='word', font=('Arial', 11),
                                 height=6, bg='#f8f9fa', fg='#2c3e50')
        input_scrollbar = tk.Scrollbar(input_container, orient='vertical', command=self.input_text.yview)
        self.input_text.configure(yscrollcommand=input_scrollbar.set)
        
        self.input_text.pack(side='left', fill='both', expand=True)
        input_scrollbar.pack(side='right', fill='y')
        
        # Vincular evento de cambio de texto
        self.input_text.bind('<KeyRelease>', self.on_text_change)
        self.input_text.bind('<Button-1>', self.on_text_change)
        self.input_text.bind('<FocusOut>', self.on_text_change)
        
        # Frame para configuración y QR generado
        qr_frame = tk.Frame(generator_frame, bg='white')
        qr_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Frame izquierdo para configuración
        config_frame = tk.LabelFrame(qr_frame, text="Configuración", bg='white', font=('Arial', 12, 'bold'))
        config_frame.pack(side='left', fill='y', padx=(0, 10))
        
        # Opciones de configuración
        tk.Label(config_frame, text="Tamaño:", bg='white', font=('Arial', 10)).pack(pady=(15, 5))
        self.size_var = tk.StringVar(value="10")
        size_spinbox = tk.Spinbox(config_frame, from_=5, to=20, textvariable=self.size_var,
                                 width=10, command=self.on_config_change)
        size_spinbox.pack(pady=(0, 10))
        
        tk.Label(config_frame, text="Borde:", bg='white', font=('Arial', 10)).pack(pady=(10, 5))
        self.border_var = tk.StringVar(value="4")
        border_spinbox = tk.Spinbox(config_frame, from_=1, to=10, textvariable=self.border_var,
                                   width=10, command=self.on_config_change)
        border_spinbox.pack(pady=(0, 10))
        
        # Sección para logo/imagen
        tk.Label(config_frame, text="Logo en QR:", bg='white', font=('Arial', 10, 'bold')).pack(pady=(15, 5))
        
        # Preview del logo seleccionado
        self.logo_preview = tk.Label(config_frame, text="Sin logo", bg='#ecf0f1', 
                                    width=15, height=6)
        self.logo_preview.pack(pady=(0, 10))
        
        # Botones para manejo de logo
        logo_buttons_frame = tk.Frame(config_frame, bg='white')
        logo_buttons_frame.pack(pady=(0, 10))
        
        tk.Button(logo_buttons_frame, text="📁 Logo", command=self.select_logo_file,
                 bg='#8e44ad', fg='white', font=('Arial', 8), padx=8, pady=2).pack(pady=2, fill='x')
        
        tk.Button(logo_buttons_frame, text="🖼️ Galería", command=self.select_from_gallery,
                 bg='#e67e22', fg='white', font=('Arial', 8), padx=8, pady=2).pack(pady=2, fill='x')
        
        tk.Button(logo_buttons_frame, text="❌ Quitar", command=self.remove_logo,
                 bg='#95a5a6', fg='white', font=('Arial', 8), padx=8, pady=2).pack(pady=2, fill='x')
        
        tk.Button(config_frame, text="💾 Guardar QR", command=self.save_qr,
                 bg='#27ae60', fg='white', font=('Arial', 10), padx=15, pady=5).pack(pady=2, fill='x')
        
        # Frame derecho para mostrar QR
        display_frame = tk.LabelFrame(qr_frame, text="QR Generado", bg='white', font=('Arial', 12, 'bold'))
        display_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        self.qr_display_label = tk.Label(display_frame, text="Ingrese texto para generar QR", 
                                        bg='#ecf0f1')
        self.qr_display_label.pack(pady=20, padx=20, fill='both', expand=True)
        
    def create_gallery_tab(self):
        # Frame para galería de imágenes
        gallery_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(gallery_frame, text="🖼️ Galería")
        
        # Instrucciones
        instructions = tk.Label(gallery_frame, 
                               text="Esta sección permite agregar imágenes sin afectar los QR generados.\n"
                                    "Puedes usar estas imágenes como referencia o decoración.",
                               bg='white', font=('Arial', 11), fg='#7f8c8d', wraplength=600)
        instructions.pack(pady=20)
        
        # Frame de botones
        button_frame = tk.Frame(gallery_frame, bg='white')
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="📁 Agregar Imagen", command=self.add_gallery_image,
                 bg='#9b59b6', fg='white', font=('Arial', 12), padx=20).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="🗑️ Limpiar Galería", command=self.clear_gallery,
                 bg='#e67e22', fg='white', font=('Arial', 12), padx=20).pack(side='left', padx=10)
        
        # Frame con scroll para galería
        canvas_frame = tk.Frame(gallery_frame, bg='white')
        canvas_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        self.gallery_canvas = tk.Canvas(canvas_frame, bg='#f8f9fa')
        gallery_scrollbar = tk.Scrollbar(canvas_frame, orient='vertical', command=self.gallery_canvas.yview)
        self.gallery_canvas.configure(yscrollcommand=gallery_scrollbar.set)
        
        self.gallery_frame_inner = tk.Frame(self.gallery_canvas, bg='#f8f9fa')
        self.gallery_canvas.create_window((0, 0), window=self.gallery_frame_inner, anchor='nw')
        
        self.gallery_canvas.pack(side='left', fill='both', expand=True)
        gallery_scrollbar.pack(side='right', fill='y')
        
        self.gallery_images = []
        
    def load_image(self):
        file_path = filedialog.askopenfilename(
            title="Seleccionar imagen",
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp"), ("Todos los archivos", "*.*")]
        )
        
        if file_path:
            try:
                # Cargar y redimensionar imagen
                image = Image.open(file_path)
                image = self.resize_image(image, (400, 300))
                photo = ImageTk.PhotoImage(image)
                
                self.image_label.configure(image=photo, text="")
                self.image_label.image = photo
                self.current_image = file_path
                
                # Decodificar QR
                self.decode_qr_from_file(file_path)
                
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la imagen: {str(e)}")
    
    def toggle_camera(self):
        if not self.camera_active:
            self.start_camera()
        else:
            self.stop_camera()
    
    def start_camera(self):
        try:
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                messagebox.showerror("Error", "No se pudo acceder a la cámara")
                return
            
            self.camera_active = True
            self.camera_thread = threading.Thread(target=self.camera_loop)
            self.camera_thread.daemon = True
            self.camera_thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al iniciar cámara: {str(e)}")
    
    def stop_camera(self):
        self.camera_active = False
        if self.cap:
            self.cap.release()
    
    def camera_loop(self):
        while self.camera_active:
            try:
                ret, frame = self.cap.read()
                if ret:
                    # Convertir frame para tkinter
                    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    image = Image.fromarray(frame_rgb)
                    image = self.resize_image(image, (400, 300))
                    photo = ImageTk.PhotoImage(image)
                    
                    self.root.after(0, lambda: self.update_camera_display(photo, frame))
                    
                    # Buscar códigos QR
                    self.decode_qr_from_frame(frame)
                    
                time.sleep(0.1)
            except Exception as e:
                print(f"Error en cámara: {e}")
                break
    
    def update_camera_display(self, photo, frame):
        if self.camera_active:
            self.image_label.configure(image=photo, text="")
            self.image_label.image = photo
    
    def decode_qr_from_file(self, file_path):
        try:
            image = cv2.imread(file_path)
            codes = pyzbar.decode(image)
            self.display_qr_results(codes)
        except Exception as e:
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, f"Error al decodificar: {str(e)}")
    
    def decode_qr_from_frame(self, frame):
        try:
            codes = pyzbar.decode(frame)
            if codes:
                self.root.after(0, lambda: self.display_qr_results(codes))
        except Exception as e:
            pass
    
    def display_qr_results(self, codes):
        self.result_text.delete(1.0, tk.END)
        
        if codes:
            for i, code in enumerate(codes, 1):
                data = code.data.decode('utf-8')
                code_type = code.type
                
                self.result_text.insert(tk.END, f"🔍 Código QR #{i}\n")
                self.result_text.insert(tk.END, f"Tipo: {code_type}\n")
                self.result_text.insert(tk.END, f"Contenido:\n{data}\n")
                self.result_text.insert(tk.END, "-" * 50 + "\n\n")
        else:
            self.result_text.insert(tk.END, "No se encontraron códigos QR en la imagen.")
    
    def on_text_change(self, event=None):
        # Generar QR automáticamente cuando cambie el texto
        self.root.after(100, self.generate_qr)
    
    def on_config_change(self):
        # Regenerar QR cuando cambie la configuración
        self.generate_qr()
    
    def generate_qr(self):
        text = self.input_text.get(1.0, tk.END).strip()
        
        if not text:
            self.qr_display_label.configure(image="", text="Ingrese texto para generar QR")
            self.qr_display_label.image = None
            self.qr_image = None
            return
        
        try:
            # Configuración del QR
            box_size = int(self.size_var.get())
            border = int(self.border_var.get())
            
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,  # Mayor corrección de errores para logos
                box_size=box_size,
                border=border,
            )
            
            qr.add_data(text)
            qr.make(fit=True)
            
            # Crear imagen QR
            qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
            
            # Agregar logo si está seleccionado
            if self.selected_logo:
                qr_img = self.add_logo_to_qr(qr_img)
            
            # Redimensionar para mostrar
            display_img = self.resize_image(qr_img, (300, 300))
            photo = ImageTk.PhotoImage(display_img)
            
            self.qr_display_label.configure(image=photo, text="")
            self.qr_display_label.image = photo
            self.qr_image = qr_img
            
        except Exception as e:
            self.qr_display_label.configure(image="", text=f"Error: {str(e)}")
            self.qr_display_label.image = None
    
    def add_logo_to_qr(self, qr_img):
        """Agrega un logo al centro del código QR"""
        try:
            # Abrir y procesar logo
            logo = Image.open(self.selected_logo)
            
            # Calcular tamaño del logo (aproximadamente 1/5 del QR)
            qr_width, qr_height = qr_img.size
            logo_size = min(qr_width, qr_height) // 5
            
            # Redimensionar logo manteniendo proporción
            logo.thumbnail((logo_size, logo_size), Image.Resampling.LANCZOS)
            
            # Crear una versión con bordes redondeados (opcional)
            logo = logo.convert("RGBA")
            
            # Calcular posición centrada
            logo_pos = ((qr_width - logo.width) // 2, (qr_height - logo.height) // 2)
            
            # Crear una copia del QR para no modificar el original
            qr_with_logo = qr_img.copy()
            qr_with_logo.paste(logo, logo_pos, logo if logo.mode == 'RGBA' else None)
            
            return qr_with_logo
            
        except Exception as e:
            print(f"Error al agregar logo: {e}")
            return qr_img
    
    def select_logo_file(self):
        """Seleccionar archivo de logo desde explorador"""
        file_path = filedialog.askopenfilename(
            title="Seleccionar logo para QR",
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp"), ("Todos los archivos", "*.*")]
        )
        
        if file_path:
            self.selected_logo = file_path
            self.update_logo_preview()
            self.generate_qr()  # Regenerar QR con logo
    
    def select_from_gallery(self):
        """Mostrar ventana para seleccionar imagen de la galería"""
        if not self.gallery_logo_images:
            messagebox.showinfo("Info", "No hay imágenes en la galería.\nAgrega imágenes en la pestaña Galería primero.")
            return
        
        # Crear ventana de selección
        gallery_window = tk.Toplevel(self.root)
        gallery_window.title("Seleccionar imagen de galería")
        gallery_window.geometry("400x500")
        gallery_window.configure(bg='white')
        
        tk.Label(gallery_window, text="Selecciona una imagen para usar como logo:", 
                bg='white', font=('Arial', 12, 'bold')).pack(pady=10)
        
        # Frame con scroll
        canvas = tk.Canvas(gallery_window, bg='white')
        scrollbar = tk.Scrollbar(gallery_window, orient='vertical', command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        frame = tk.Frame(canvas, bg='white')
        canvas.create_window((0, 0), window=frame, anchor='nw')
        
        # Agregar imágenes
        for i, img_path in enumerate(self.gallery_logo_images):
            try:
                img = Image.open(img_path)
                img = self.resize_image(img, (120, 90))
                photo = ImageTk.PhotoImage(img)
                
                img_frame = tk.Frame(frame, bg='white', relief='raised', borderwidth=1)
                img_frame.pack(pady=5, padx=10, fill='x')
                
                img_label = tk.Label(img_frame, image=photo, bg='white')
                img_label.image = photo
                img_label.pack(side='left', padx=10, pady=5)
                
                info_frame = tk.Frame(img_frame, bg='white')
                info_frame.pack(side='right', fill='both', expand=True, padx=10)
                
                filename = img_path.split('/')[-1]
                tk.Label(info_frame, text=filename, bg='white', font=('Arial', 9), 
                        wraplength=200).pack(anchor='w')
                
                select_btn = tk.Button(info_frame, text="✓ Seleccionar", 
                                     command=lambda path=img_path, win=gallery_window: self.use_gallery_image_as_logo(path, win),
                                     bg='#2ecc71', fg='white', font=('Arial', 9))
                select_btn.pack(anchor='w', pady=5)
                
            except Exception as e:
                print(f"Error cargando imagen {img_path}: {e}")
        
        canvas.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y')
        
        frame.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
    
    def use_gallery_image_as_logo(self, image_path, window=None):
        """Usar imagen de galería como logo"""
        self.selected_logo = image_path
        self.update_logo_preview()
        self.generate_qr()  # Regenerar QR con logo
        
        if window:
            window.destroy()
        
        messagebox.showinfo("Éxito", "Logo aplicado al código QR")
    
    def remove_logo(self):
        """Quitar logo del QR"""
        self.selected_logo = None
        self.update_logo_preview()
        self.generate_qr()  # Regenerar QR sin logo
    
    def update_logo_preview(self):
        """Actualizar preview del logo seleccionado"""
        if self.selected_logo:
            try:
                img = Image.open(self.selected_logo)
                img = self.resize_image(img, (60, 45))
                photo = ImageTk.PhotoImage(img)
                
                self.logo_preview.configure(image=photo, text="")
                self.logo_preview.image = photo
            except Exception as e:
                self.logo_preview.configure(image="", text="Error logo")
                self.logo_preview.image = None
        else:
            self.logo_preview.configure(image="", text="Sin logo")
            self.logo_preview.image = None
    
    def save_qr(self):
        if not self.qr_image:
            messagebox.showwarning("Advertencia", "No hay código QR generado para guardar.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("Todos los archivos", "*.*")]
        )
        
        if file_path:
            try:
                self.qr_image.save(file_path)
                messagebox.showinfo("Éxito", f"QR guardado como: {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar: {str(e)}")
    
    def add_gallery_image(self):
        file_path = filedialog.askopenfilename(
            title="Agregar imagen a galería",
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp"), ("Todos los archivos", "*.*")]
        )
        
        if file_path:
            try:
                # Cargar y redimensionar imagen
                image = Image.open(file_path)
                image = self.resize_image(image, (200, 150))
                photo = ImageTk.PhotoImage(image)
                
                # Crear frame para la imagen con botón de selección
                img_frame = tk.Frame(self.gallery_frame_inner, relief='raised', borderwidth=2, bg='white')
                img_frame.pack(pady=10, padx=10, fill='x')
                
                # Etiqueta con la imagen
                img_label = tk.Label(img_frame, image=photo, cursor='hand2')
                img_label.image = photo
                img_label.pack(pady=5)
                
                # Nombre del archivo
                filename = file_path.split('/')[-1]
                name_label = tk.Label(img_frame, text=filename, font=('Arial', 9), wraplength=180, bg='white')
                name_label.pack()
                
                # Botón para usar como logo
                use_button = tk.Button(img_frame, text="📌 Usar como Logo", 
                                     command=lambda path=file_path: self.use_gallery_image_as_logo(path),
                                     bg='#3498db', fg='white', font=('Arial', 8), pady=2)
                use_button.pack(pady=5)
                
                self.gallery_images.append(img_frame)
                self.gallery_logo_images.append(file_path)  # Guardar path original
                
                # Actualizar scroll region
                self.gallery_frame_inner.update_idletasks()
                self.gallery_canvas.configure(scrollregion=self.gallery_canvas.bbox("all"))
                
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo agregar la imagen: {str(e)}")
    
    def clear_gallery(self):
        for img_frame in self.gallery_images:
            img_frame.destroy()
        self.gallery_images.clear()
        self.gallery_logo_images.clear()
        self.gallery_canvas.configure(scrollregion=self.gallery_canvas.bbox("all"))
    
    def resize_image(self, image, size):
        """Redimensiona imagen manteniendo proporción"""
        image.thumbnail(size, Image.Resampling.LANCZOS)
        return image
    
    def __del__(self):
        if self.cap:
            self.cap.release()

def main():
    root = tk.Tk()
    app = QRApplication(root)
    
    # Manejar cierre de ventana
    def on_closing():
        app.stop_camera()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()