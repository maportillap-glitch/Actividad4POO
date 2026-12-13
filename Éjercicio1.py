
import tkinter as tk
from tkinter import scrolledtext


class PruebaExcepciones:

    def __init__(self, ventana):

        self.ventana = ventana
        self.ventana.title("PruebaExcepciones")
        self.ventana.geometry("380x280")
        self.ventana.resizable(False, False)

        # BOTON EJECUTAR
        self.boton = tk.Button(
            ventana,
            text="Ejecutar",
            width=12,
            command=self.main
        )
        self.boton.pack(pady=15)

        # AREA DE TEXTO
        self.resultado = scrolledtext.ScrolledText(
            ventana,
            width=42,
            height=10,
            font=("Courier New", 10),
            wrap=tk.WORD
        )
        self.resultado.pack(padx=15, pady=5)

    # METODO MAIN
    def main(self):

        # Limpiar pantalla
        self.resultado.delete("1.0", tk.END)

        # PRIMER BLOQUE TRY
        try:

            self.imprimir("Ingresando al primer try")

            cociente = 10000 / 0

            self.imprimir("Después de la división")

        except ZeroDivisionError:

            self.imprimir("División por cero")

        finally:

            self.imprimir("Ingresando al primer finally")

        # SEGUNDO BLOQUE TRY
        try:

            self.imprimir("Ingresando al segundo try")

            objeto = None

            objeto.toString()

            self.imprimir("Imprimiendo objeto")

        except ZeroDivisionError:

            self.imprimir("División por cero")

        except Exception:

            self.imprimir("Ocurrió una excepción")

        finally:

            self.imprimir("Ingresando al segundo finally")

    # METODO PARA IMPRIMIR EN PANTALLA
    def imprimir(self, mensaje):

        self.resultado.insert(
            tk.END,
            mensaje + "\n"
        )


# PROGRAMA PRINCIPAL
if __name__ == "__main__":

    ventana = tk.Tk()

    aplicacion = PruebaExcepciones(ventana)

    ventana.mainloop()
