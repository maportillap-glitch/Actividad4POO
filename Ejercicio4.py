import tkinter as tk
from tkinter import messagebox

MIN_INTEGRANTES = 2
MAX_INTEGRANTES = 3
LONGITUD_MAXIMA = 20  # los textos deben tener MENOS de 20 caracteres


class DatoInvalidoError(Exception):
    pass


class EquipoLlenoError(Exception):
    pass


class Programador:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"


class EquipoMaratonProgramacion:
    def __init__(self, nombre, universidad, lenguaje):
        self.nombre = nombre
        self.universidad = universidad
        self.lenguaje = lenguaje
        self.tamano = 0  # cantidad de programadores del equipo
        self.programadores = []

    def esta_completo(self):
        return self.tamano == MAX_INTEGRANTES

    def agregar_programador(self, nombre, apellidos):
        if self.esta_completo():
            raise EquipoLlenoError(
                f"El equipo está lleno: máximo {MAX_INTEGRANTES} integrantes."
            )
        self.validar_programador(nombre, apellidos)
        programador = Programador(nombre.strip(), apellidos.strip())
        self.programadores.append(programador)
        self.tamano += 1
        return programador

    def validar_programador(self, nombre, apellidos):
        self._validar_texto(nombre, "El nombre", "puede", "el nombre")
        self._validar_texto(apellidos, "Los apellidos", "pueden", "los apellidos")

    @staticmethod
    def _validar_texto(valor, sujeto, verbo, objeto):
        valor = valor.strip()
        if valor == "":
            raise DatoInvalidoError(f"Debe ingresar {objeto}.")
        if any(c.isdigit() for c in valor):
            raise DatoInvalidoError(f"{sujeto} no {verbo} tener dígitos.")
        if not all(c.isalpha() or c.isspace() for c in valor):
            raise DatoInvalidoError(f"{sujeto} solo {verbo} contener letras.")
        if len(valor) >= LONGITUD_MAXIMA:
            raise DatoInvalidoError(
                f"{sujeto} no {verbo} tener {LONGITUD_MAXIMA} o más caracteres."
            )


class VentanaMaraton:
    def __init__(self, root):
        self.equipo = None
        self.ent_equipo = None
        self.ent_universidad = None
        self.ent_lenguaje = None
        self.ent_nombre = None
        self.ent_apellidos = None
        self.txt_salida = None
        self._crear_componentes(root)

    def _crear_componentes(self, root):
        root.title("EquipoMaratónProgramación")
        root.resizable(False, False)

        def fila(texto, numero):
            tk.Label(root, text=texto).grid(row=numero, column=0, padx=8, pady=4, sticky="e")
            entrada = tk.Entry(root, width=22)
            entrada.grid(row=numero, column=1, padx=8, pady=4, sticky="w")
            return entrada

        self.ent_equipo = fila("Nombre del equipo =", 0)
        self.ent_universidad = fila("Universidad =", 1)
        self.ent_lenguaje = fila("Lenguaje de programación =", 2)
        tk.Button(root, text="Crear Equipo", command=self._crear_equipo).grid(
            row=3, column=0, columnspan=2, pady=6
        )

        self.ent_nombre = fila("Nombre del integrante =", 4)
        self.ent_apellidos = fila("Apellidos del integrante =", 5)
        tk.Button(root, text="Añadir Integrante", command=self._anadir_integrante).grid(
            row=6, column=0, columnspan=2, pady=6
        )

        self.txt_salida = tk.Text(root, width=46, height=10, state="disabled", font=("Consolas", 10))
        self.txt_salida.grid(row=7, column=0, columnspan=2, padx=12, pady=(4, 12))

    def _escribir(self, texto, limpiar=False):
        self.txt_salida.config(state="normal")
        if limpiar:
            self.txt_salida.delete("1.0", tk.END)
        self.txt_salida.insert(tk.END, texto + "\n")
        self.txt_salida.config(state="disabled")

    def _crear_equipo(self):
        nombre = self.ent_equipo.get().strip()
        universidad = self.ent_universidad.get().strip()
        lenguaje = self.ent_lenguaje.get().strip()
        if nombre == "" or universidad == "" or lenguaje == "":
            messagebox.showerror("Excepción", "Debe completar los datos del equipo.")
            return
        self.equipo = EquipoMaratonProgramacion(nombre, universidad, lenguaje)
        self._escribir(f"Equipo creado: {nombre}", limpiar=True)
        self.ent_nombre.focus()

    def _anadir_integrante(self):
        if self.equipo is None:
            messagebox.showerror("Excepción", "Primero debe crear el equipo.")
            return
        try:
            programador = self.equipo.agregar_programador(
                self.ent_nombre.get(), self.ent_apellidos.get()
            )
        except (DatoInvalidoError, EquipoLlenoError) as error:
            messagebox.showerror("Excepción", str(error))
            return

        self._escribir(str(programador))
        self.ent_nombre.delete(0, tk.END)
        self.ent_apellidos.delete(0, tk.END)
        self.ent_nombre.focus()
        if self.equipo.esta_completo():
            self._escribir("El equipo está completo.")


if __name__ == "__main__":
    root = tk.Tk()
    VentanaMaraton(root)
    root.mainloop()