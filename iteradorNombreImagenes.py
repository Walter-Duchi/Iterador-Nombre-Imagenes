import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading

class ImageRenamerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Iterador de Nombre de Imágenes")
        self.root.geometry("800x500")
        self.root.minsize(600, 400)
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()
        self.create_widgets()
        self.images_data = []
        self.preview_image = None

    def configure_styles(self):
        self.bg_color = "#ecf0f1"
        self.header_color = "#2c3e50"
        self.accent_color = "#3498db"
        self.root.configure(bg=self.bg_color)
        self.style.configure('TFrame', background=self.bg_color)
        self.style.configure('Header.TFrame', background=self.header_color)
        self.style.configure('Header.TLabel', background=self.header_color, foreground='white', font=('Segoe UI', 14, 'bold'))
        self.style.configure('TButton', font=('Segoe UI', 10), padding=6)
        self.style.map('TButton', background=[('active', self.accent_color)])
        self.style.configure('Treeview', font=('Segoe UI', 9), rowheight=25)
        self.style.configure('Treeview.Heading', font=('Segoe UI', 9, 'bold'))

    def create_widgets(self):
        header = ttk.Frame(self.root, style='Header.TFrame', height=60)
        header.pack(fill=tk.X)
        header_label = ttk.Label(header, text="ITERADOR DE NOMBRE DE IMÁGENES", style='Header.TLabel')
        header_label.pack(pady=15)

        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        left_panel = ttk.Frame(main_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        sel_frame = ttk.Frame(left_panel)
        sel_frame.pack(fill=tk.X, pady=(0, 5))
        self.folder_path = tk.StringVar()
        ttk.Label(sel_frame, text="Carpeta:").pack(side=tk.LEFT)
        ttk.Entry(sel_frame, textvariable=self.folder_path, width=40).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        ttk.Button(sel_frame, text="Seleccionar", command=self.select_folder).pack(side=tk.LEFT)

        tree_frame = ttk.Frame(left_panel)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        self.tree = ttk.Treeview(tree_frame, columns=("current", "new"), show='headings', selectmode='extended')
        self.tree.heading("current", text="Nombre Actual")
        self.tree.heading("new", text="Nuevo Nombre")
        self.tree.column("current", width=250)
        self.tree.column("new", width=250)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)

        right_panel = ttk.Frame(main_frame, width=200)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        right_panel.pack_propagate(False)

        ttk.Label(right_panel, text="Vista Previa", font=('Segoe UI', 10, 'bold')).pack(pady=5)
        self.preview_canvas = tk.Canvas(right_panel, bg='white', width=180, height=180, highlightthickness=1, highlightbackground="#bdc3c7")
        self.preview_canvas.pack(pady=5)
        self.preview_canvas.create_text(90, 90, text="Sin imagen", fill="gray")

        self.progress = ttk.Progressbar(right_panel, mode='determinate')
        self.progress.pack(fill=tk.X, pady=5)

        self.status_label = ttk.Label(right_panel, text="Listo", wraplength=180)
        self.status_label.pack(pady=5)

        self.rename_btn = ttk.Button(right_panel, text="Renombrar Imágenes", command=self.start_renaming)
        self.rename_btn.pack(pady=10, fill=tk.X)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)
            self.scan_images(folder)

    def scan_images(self, folder):
        self.images_data.clear()
        self.tree.delete(*self.tree.get_children())
        self.preview_canvas.delete("all")
        self.preview_canvas.create_text(90, 90, text="Sin imagen", fill="gray")
        self.status_label.config(text="Escaneando...")
        try:
            files = os.listdir(folder)
            images = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]
            if not images:
                messagebox.showinfo("Sin imágenes", "No se encontraron imágenes en la carpeta seleccionada.")
                self.status_label.config(text="Listo")
                return
            images_with_dates = []
            for img in images:
                img_path = os.path.join(folder, img)
                ctime = os.path.getctime(img_path)
                images_with_dates.append((img, img_path, ctime))
            images_with_dates.sort(key=lambda x: x[2])
            self.images_data = []
            for i, (name, path, ctime) in enumerate(images_with_dates):
                new_name = f"imagen_{i+1}.jpg"
                self.images_data.append((path, new_name, ctime))
                self.tree.insert('', tk.END, values=(name, new_name))
            self.status_label.config(text=f"{len(self.images_data)} imágenes encontradas.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al escanear: {e}")
            self.status_label.config(text="Error")

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            idx = self.tree.index(selected[0])
            if idx < len(self.images_data):
                path = self.images_data[idx][0]
                self.show_preview(path)
        else:
            self.preview_canvas.delete("all")
            self.preview_canvas.create_text(90, 90, text="Sin imagen", fill="gray")

    def show_preview(self, path):
        try:
            img = Image.open(path)
            img.thumbnail((180, 180))
            self.preview_image = ImageTk.PhotoImage(img)
            self.preview_canvas.delete("all")
            self.preview_canvas.create_image(90, 90, image=self.preview_image)
        except Exception:
            self.preview_canvas.delete("all")
            self.preview_canvas.create_text(90, 90, text="Vista previa no disponible", fill="red")

    def start_renaming(self):
        if not self.images_data:
            messagebox.showwarning("Sin datos", "Primero selecciona una carpeta con imágenes.")
            return
        if not messagebox.askyesno("Confirmar", f"Se renombrarán {len(self.images_data)} imágenes. ¿Continuar?"):
            return
        self.rename_btn.config(state=tk.DISABLED)
        threading.Thread(target=self.rename_images, daemon=True).start()

    def rename_images(self):
        total = len(self.images_data)
        self.progress['maximum'] = total
        self.status_label.config(text="Renombrando...")
        folder = self.folder_path.get()
        errors = []
        for i, (old_path, new_name, _) in enumerate(self.images_data):
            new_path = os.path.join(folder, new_name)
            try:
                if not old_path.lower().endswith('.jpg'):
                    with Image.open(old_path) as img:
                        rgb_img = img.convert('RGB')
                        rgb_img.save(new_path)
                    os.remove(old_path)
                else:
                    os.rename(old_path, new_path)
            except Exception as e:
                errors.append(f"{os.path.basename(old_path)}: {e}")
            self.progress['value'] = i + 1
            self.root.after(0, self.update_progress, i + 1)
        self.root.after(0, self.renaming_done, errors)

    def update_progress(self, val):
        self.progress['value'] = val
        self.status_label.config(text=f"Renombrando... {val} de {self.progress['maximum']}")

    def renaming_done(self, errors):
        self.rename_btn.config(state=tk.NORMAL)
        self.progress['value'] = 0
        if errors:
            messagebox.showerror("Errores", "Algunas imágenes no se pudieron renombrar:\n" + "\n".join(errors))
            self.status_label.config(text="Completado con errores.")
        else:
            messagebox.showinfo("Éxito", "Todas las imágenes han sido renombradas exitosamente.")
            self.status_label.config(text="Renombrado completado.")
            self.scan_images(self.folder_path.get())

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageRenamerApp(root)
    root.mainloop()
