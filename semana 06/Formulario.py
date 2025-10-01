import tkinter as tk
import time

class Formulario:
    def __init__(self):
        self.Ventana = tk.Tk()
        self.Ventana.title("Registro de Vehículos")
        self.Ventana.geometry("400x350")

        self.placa_var = tk.StringVar()
        self.marca_var = tk.StringVar()
        self.color_var = tk.StringVar()
        self.tipo_var = tk.StringVar()

        self.createWidgets()
        self.registros = []

    def createWidgets(self):
        tk.Label(self.Ventana, text="Placa:").grid(row=0, column=0, pady=5)
        self.placa_entry = tk.Entry(self.Ventana, textvariable=self.placa_var)
        self.placa_entry.grid(row=0, column=1, pady=5)

        tk.Label(self.Ventana, text="Marca:").grid(row=1, column=0, pady=5)
        self.marca_entry = tk.Entry(self.Ventana, textvariable=self.marca_var)
        self.marca_entry.grid(row=1, column=1, pady=5)

        tk.Label(self.Ventana, text="Color:").grid(row=2, column=0, pady=5)
        self.color_entry = tk.Entry(self.Ventana, textvariable=self.color_var)
        self.color_entry.grid(row=2, column=1, pady=5)

        tk.Label(self.Ventana, text="Tipo:").grid(row=3, column=0, pady=5)
        self.tipo_entry = tk.Entry(self.Ventana, textvariable=self.tipo_var)
        self.tipo_entry.grid(row=3, column=1, pady=5)

        tk.Button(self.Ventana, text="Guardar", command=self.guardaVehiculo).grid(row=4, column=0, columnspan=2, pady=5)
        tk.Button(self.Ventana, text="Limpiar", command=self.limpiarCampos).grid(row=5, column=0, columnspan=2, pady=5)
        tk.Button(self.Ventana, text="Mostrar Registros", command=self.mostrarRegistros).grid(row=6, column=0, columnspan=2, pady=5)

        self.resultado_label = tk.Label(self.Ventana, text="", justify="left")
        self.resultado_label.grid(row=7, column=0, columnspan=2, pady=10)

    def guardaVehiculo(self):
        placa = self.placa_var.get()
        marca = self.marca_var.get()
        color = self.color_var.get()
        tipo = self.tipo_var.get()

        if not placa or not marca or not color or not tipo:
            self.resultado_label.config(text="Todos los campos son obligatorios", fg="red")
            return

        hora_ingreso = time.strftime("%H:%M:%S")

        vehiculo = {
            "placa": placa,
            "marca": marca,
            "color": color,
            "tipo": tipo,
            "hora_ingreso": hora_ingreso
        }

        self.registros.append(vehiculo)
        self.resultado_label.config(text="Vehículo guardado exitosamente", fg="green")
        self.limpiarCampos()

    def limpiarCampos(self):
        self.placa_var.set("")
        self.marca_var.set("")
        self.color_var.set("")
        self.tipo_var.set("")
        self.resultado_label.config(text="")

    def mostrarRegistros(self):
        if not self.registros:
            self.resultado_label.config(text="No hay registros para mostrar", fg="red")
            return

        registros_text = "\n".join(
            [f"{r['placa']} | {r['marca']} | {r['color']} | {r['tipo']} | {r['hora_ingreso']}" for r in self.registros]
        )

        print("Registros de vehículos:")
        print(registros_text)

        self.resultado_label.config(text=registros_text, fg="black")
