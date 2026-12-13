import tkinter as tk
from tkinter import filedialog, scrolledtext

TAMANO_BLOQUE = 1024  # bytes que se leen en cada paso del flujo


class LeerArchivo:
    def __init__(self, ruta=""):
        self.ruta = ruta

    def leer(self):
        """Lee el archivo como un flujo de bytes y devuelve su contenido como texto."""
        datos = bytearray()
        with open(self.ruta, "rb") as flujo:
            while True:
                bloque = flujo.read(TAMANO_BLOQUE)
                if not bloque:
                    break
                datos.extend(bloque)
        try:
            return datos.decode("utf-8-sig")
        except UnicodeDecodeError:
            return datos.decode("latin-1")


class VentanaLeerArchivo:
    def __init__(self, root):
        self.ent_ruta = None
        self.txt_contenido = None
        self._crear_componentes(root)

    def _crear_componentes(self, root):
        root.title("LeerArchivo")
        root.geometry("460x360")

        superior = tk.Frame(root)
        superior.pack(pady=(14, 6))
        self.ent_ruta = tk.Entry(superior, width=40)
        self.ent_ruta.insert(0, "prueba.txt")
        self.ent_ruta.pack(side="left", padx=(0, 6))
        tk.Button(superior, text="Buscar", command=self._buscar).pack(side="left")

        tk.Button(root, text="Leer Archivo", command=self._leer).pack(pady=6)

        self.txt_contenido = scrolledtext.ScrolledText(
            root, width=54, height=14, wrap="word", font=("Consolas", 10), state="disabled"
        )
        self.txt_contenido.pack(padx=12, pady=(4, 12), fill="both", expand=True)

    def _mostrar(self, texto):
        self.txt_contenido.config(state="normal")
        self.txt_contenido.delete("1.0", tk.END)
        self.txt_contenido.insert(tk.END, texto)
        self.txt_contenido.config(state="disabled")

    def _buscar(self):
        ruta = filedialog.askopenfilename(
            title="Seleccione un archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if ruta:
            self.ent_ruta.delete(0, tk.END)
            self.ent_ruta.insert(0, ruta)

    def _leer(self):
        ruta = self.ent_ruta.get().strip()
        if ruta == "":
            self._mostrar("Ingrese o busque la ruta del archivo.")
            return
        try:
            self._mostrar(LeerArchivo(ruta).leer())
        except OSError:
            self._mostrar("No se pudo leer el archivo.")


if __name__ == "__main__":
    root = tk.Tk()
    VentanaLeerArchivo(root)
    root.mainloop()