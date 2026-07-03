'''Interfaz gráfica de usuario (GUI) para simular nuestro propio editor de texto. Utiliza componentes estándar de GUI, incluyendo etiquetas, botones y
campos de entrada. Con la capacidad de abrir y guardar archivos.'''

import tkinter as tk
from tkinter import filedialog  # muestra ventanas para abrir y guardar archivos
from tkinter import messagebox

class TextEditor:
    # crear la ventana del editor de texto
    def __init__(self, root):
        self.root = root  # creamos la ventana
        self.root.geometry("700x400")
        self.root.minsize(400,250)  # define el tamaño mínimo al que se puede minimizar
        self.root.title("Text Editor")

        #--- GUI elements ---
        #Crear un main frame para posicionar correctamente el widget text y botones
        main_frame = tk.Frame(root)
        main_frame.grid(row=0, column=0, sticky="nsew") # el widget se estira en todas las direcciones (equivale a .pack(fill="both"))

        # Permitir que el main frame crezca al maximizar la ventana
        root.rowconfigure(0, weight=1)  # weight indica cuánto espacio extra recibe esa fila/columna al redimensionar la ventana (weight=0 --> no se expanda / weight=1 --> se expande proporcionalmente)
        root.columnconfigure(0, weight=1)

        # configurar lo de dentro del main frame
        main_frame.rowconfigure(1, weight=1)   # row=1 y column=0 (donde está el Text, sí se estira), el resto (donde los botones) no se estiran
        main_frame.columnconfigure(0, weight=1) 

        # Boton "File" desplegable
        menubutton = tk.Menubutton(main_frame, text="File", relief="raised")  # relief="raised" --> efecto visual de botón elevado
        menubutton.grid(row=0, column=0, sticky="w", padx=10, pady=5)

        menu = tk.Menu(menubutton, tearoff=0)  # tearoff=0 --> elimina la línea punteada para separar el menú (mejor UX)
        menubutton.config(menu=menu)

        menu.add_command(label="New", command=self.clear_text)
        menu.add_command(label="Open", command=self.open_file)
        menu.add_separator()
        menu.add_command(label="Exit", command=self.root.quit) # cierra la ventana

        # Crear entrada de texto (usar Text en lugar de Entry xq Entry centra verticalmente lo que se escribe, no permite empezar en la esquina superior drcha)
        self.text = tk.Text(main_frame, font=("Arial", 12))
        self.text.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)  # padx y pady son los bordes

        self.text.mark_set("insert", "1.0") # que el cursor se posiciones simpre arriba a la izq
        self.text.focus() # para que el usuario no necesite hacer "clic" para empezar a escribir

        # Crear botones
        # Crear un button frame dentro del main frame para poder posicionar botones save y clear uno al lado de otro
        button_frame = tk.Frame(main_frame)
        button_frame.grid(row=2, column=0, pady=10)

        self.btn_save = tk.Button(button_frame, text="Save", fg="green", command=self.save_text)    
        self.btn_save.pack(side="left", padx=10)                                                    # side="left" coloca horizontalmente // padx es el espacio entre botones

        self.btn_clear = tk.Button(button_frame, text="Clear", fg="blue", command=self.clear_text) 
        self.btn_clear.pack(side="left", pady=10)

    #----Funciones de uso de botones    
    def clear_text(self):
        self.text.delete("1.0", tk.END)  # cada vez que pulsamos 'Clear' o 'New'--> borra todo lo que haya escrito en el widget Text de la ejecución anterior (0 --> desde el inicio hasta tk.END --> el final del texto)
        self.text.mark_set("insert", "1.0")
        self.text.focus()

    def save_text(self):
        # que el usuario elija dónde lo guarda: (file_path para ruta completa)
        file_path_save = filedialog.asksaveasfilename(    # abre una ventana gráfica para elegir el nombre y ubicación del archivo
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]   # filtra los tipos de archivo que se pueden guardar, mostrando un dropdown
        )
        if file_path_save:  # confirma que se ha guardado (hay file_path)
            with open(file_path_save, "w", encoding="utf-8") as f:
                f.write(self.text.get("1.0", tk.END))
            messagebox.showinfo("Saved", f"Archivo guardado en:\n{file_path_save}")  # Esto le indica al usuario que el archivo se guardó correctamente

    def open_file(self):
        # abrir el diálogo para seleccionar el archivo
        file_path_open = filedialog.askopenfilename(   
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]  # tipos de archivos que abre
        )
        if file_path_open:
            # si hemos seleccionado un archivo
            # limpiamos el contenido actual del texto
            self.text.delete("1.0", tk.END)
            # abrimos el archivo (en modo lectura para que lo pueda leer el programa)
            with open(file_path_open, "r", encoding="utf-8") as f:
                # obtener el contenido
                content = f.read()

            # insertar el contenido en el widget Text
            self.text.insert("1.0", content)

            # colocar el cursor al inicio
            self.text.mark_set("insert", "1.0")
            self.text.focus()
        
        
# Run app
root = tk.Tk()  # creamos la ventana
app = TextEditor(root)
root.mainloop()