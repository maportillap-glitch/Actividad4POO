
import tkinter as tk
from tkinter import messagebox


# EXCEPCION PERSONALIZADA
class IllegalArgumentException(Exception):
    pass


# CLASE VENDEDOR
class Vendedor:

    def __init__(self, nombre, apellidos, edad):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad

    # METODO VERIFICAR EDAD
    def verificar_edad(self):

        if self.edad < 0:
            raise IllegalArgumentException(
                "La edad no puede ser negativa"
            )

        if self.edad <= 18:
            raise IllegalArgumentException(
                "El vendedor debe ser mayor de 18 años"
            )

        if self.edad > 120:
            raise IllegalArgumentException(
                "La edad no puede ser mayor a 120"
            )

    # METODO IMPRIMIR
    def imprimir(self):

        return (
            "DATOS DEL VENDEDOR\n\n"
            f"Nombre: {self.nombre}\n"
            f"Apellidos: {self.apellidos}\n"
            f"Edad: {self.edad} años"
        )


# INTERFAZ GRAFICA
class Aplicacion:

    def __init__(self, ventana):

        self.ventana = ventana
        self.ventana.title("Clase Vendedor")
        self.ventana.geometry("400x260")
        self.ventana.resizable(False, False)

        self.crear_interfaz()

    # CREAR INTERFAZ
    def crear_interfaz(self):

        tk.Label(
            self.ventana,
            text="REGISTRO DE VENDEDOR",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        marco = tk.Frame(self.ventana)
        marco.pack(pady=3)

        # NOMBRE
        tk.Label(
            marco,
            text="Nombre:"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.nombre = tk.Entry(
            marco,
            width=25
        )
        self.nombre.grid(row=0, column=1)

        # APELLIDOS
        tk.Label(
            marco,
            text="Apellidos:"
        ).grid(row=1, column=0, padx=10, pady=10)

        self.apellidos = tk.Entry(
            marco,
            width=25
        )
        self.apellidos.grid(row=1, column=1)

        # EDAD
        tk.Label(
            marco,
            text="Edad:"
        ).grid(row=2, column=0, padx=10, pady=10)

        self.edad = tk.Entry(
            marco,
            width=25
        )
        self.edad.grid(row=2, column=1)

        # UNICO BOTON
        tk.Button(
            self.ventana,
            text="Verificar e imprimir",
            width=22,
            command=self.verificar_imprimir
        ).pack(pady=20)

    # VERIFICAR E IMPRIMIR
    def verificar_imprimir(self):

        nombre = self.nombre.get().strip()
        apellidos = self.apellidos.get().strip()
        edad = self.edad.get().strip()

        # VALIDAR CAMPOS
        if not nombre or not apellidos or not edad:

            messagebox.showerror(
                "Error",
                "Todos los campos son obligatorios."
            )
            return

        # VALIDAR EDAD ENTERA
        try:
            edad = int(edad)

        except ValueError:

            messagebox.showerror(
                "Error",
                "La edad debe ser un número entero."
            )
            return

        # CREAR Y VERIFICAR VENDEDOR
        try:

            vendedor = Vendedor(
                nombre,
                apellidos,
                edad
            )

            vendedor.verificar_edad()

            # IMPRIMIR DATOS
            messagebox.showinfo(
                "Datos del vendedor",
                vendedor.imprimir()
            )

        except IllegalArgumentException as error:

            messagebox.showerror(
                "Error de edad",
                str(error)
            )


# PROGRAMA PRINCIPAL
if __name__ == "__main__":

    ventana = tk.Tk()

    aplicacion = Aplicacion(ventana)

    ventana.mainloop()
