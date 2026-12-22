import customtkinter as ctk

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

class Calculadora(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.geometry("360x480")
        
        # Visor
        self.display = ctk.CTkLabel(self, text="0", font=("Arial", 36), anchor="e")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")
        
        # Configuração dos botões (texto, linha, coluna)
        botoes = [
            ("C", 1, 0), ("←", 1, 1), ("%", 1, 2), ("/", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("*", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("+", 4, 3),
            ("0", 5, 0), (".", 5, 1), ("=", 5, 2),
        ]
        
        for texto, linha, coluna in botoes:
            btn = ctk.CTkButton(
                self, text=texto, width=75, height=75,
                font=("Arial", 20),
                command=lambda t=texto: self.on_click(t)
            )
            btn.grid(row=linha, column=coluna, padx=5, pady=5)
    
    def on_click(self, valor):
        # Lógica de processamento de cliques (a implementar conforme necessidade)
        print(f"Clicou: {valor}")

app = Calculadora()
app.mainloop()
