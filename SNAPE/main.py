import tkinter as tk

#Instanciar de la ventana principal
ventana = tk.Tk()

ventana .title("Mi ventana")
ventana.geometry ("400x300")

#Creacion de una ventana
etiqueta = tk.Label(ventana, text="Hola, mundo!")
etiqueta.pack()

#Creacion de boton
boton = tk.Button(ventana, text ="Haz click aqui")
boton.pack()

#Creacion de entrada de texto
entrada = tk.Entry(ventana)
entrada.pack

#Creacion de cuadro de texto multiples lineas
cuadro_texto = tk.Text(ventana,height=5,width=30)
cuadro_texto.pack()

#Creacion de casilla de verificacion
casilla = tk.Checkbutton(ventana, text="Acepto los terminos y condiciones")
casilla.pack()

#Creacion de barra de progreso
barra_progreso = tk.Scale(ventana,from_=0, to=100, orient=tk.HORIZONTAL)
barra_progreso.pack()


#Ejecucion del bucle principal de la ventana
ventana.mainloop()