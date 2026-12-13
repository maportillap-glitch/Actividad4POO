
import tkinter as tk
from tkinter import messagebox
import math


class CalculosNumericos:

    @staticmethod
    def logaritmo(valor):
        if valor <= 0:
            raise ArithmeticError("El valor debe ser positivo para calcular el logaritmo")
        return math.log(valor)

    @staticmethod
    def raiz(valor):
        if valor <= 0:
            raise ArithmeticError("El valor debe ser positivo para calcular la raíz cuadrada")
        return math.sqrt(valor)


def calcular():

    try:
        valor = float(entrada.get())

        resultado.delete("1.0", tk.END)

        resultado.insert(tk.END, f"Valor numérico = {valor:g}\n")

        try:
            log = CalculosNumericos.logaritmo(valor)
            resultado.insert(tk.END, f"Logaritmo = {log:.4f}\n")
        except ArithmeticError as e:
            resultado.insert(tk.END, str(e) + "\n")

        try:
            raiz = CalculosNumericos.raiz(valor)
            resultado.insert(tk.END, f"Raíz cuadrada = {raiz:.4f}\n")
        except ArithmeticError as e:
            resultado.insert(tk.END, str(e) + "\n")

    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido")


# VENTANA PRINCIPAL
ventana = tk.Tk()
ventana.title("Cálculos Numéricos")
ventana.geometry("380x280")
ventana.resizable(False, False)

tk.Label(
    ventana,
    text="Ingrese un valor numérico:"
).pack(pady=10)

entrada = tk.Entry(ventana, width=20)
entrada.pack()

tk.Button(
    ventana,
    text="Calcular",
    command=calcular
).pack(pady=15)

resultado = tk.Text(ventana, width=43, height=9)
resultado.pack(pady=5)

ventana.mainloop()
