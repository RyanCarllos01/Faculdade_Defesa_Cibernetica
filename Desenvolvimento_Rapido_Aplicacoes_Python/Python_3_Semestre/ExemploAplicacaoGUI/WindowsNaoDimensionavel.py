import tkinter as tk
janela = tk.Tk()
janela.title(" Aplicação GUI NÃO Dimensionável") 
janela.resizable(False, False)
janela.mainloop()

#A principal diferença desse exemplo em relação ao anterior está na linha 4, onde a propriedade de redimensionar a janela é colocada como “Falso”.
