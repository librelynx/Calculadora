import customtkinter as ctk

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

class Calculadora(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.geometry("360x480")

        # Estado interno
        self.expressao = ""          # o que está sendo digitado
        self.novo_operando = True    # True = próximo dígito substitui o visor
        self.operador = None         # operador pendente (+, -, *, /, %)
        self.valor_anterior = None   # valor antes do operador

        # Visor
        self.display = ctk.CTkLabel(self, text="0", font=("Arial", 36), anchor="e")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")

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

    def atualizar_visor(self):
        self.display.configure(text=self.expressao if self.expressao else "0")

    def on_click(self, valor):
        if valor == "C":
            self.expressao = ""
            self.novo_operando = True
            self.operador = None
            self.valor_anterior = None
            self.atualizar_visor()
            return

        if valor == "←":
            if not self.novo_operando and self.expressao:
                self.expressao = self.expressao[:-1]
            self.atualizar_visor()
            return

        if valor in ("+", "-", "*", "/", "%"):
            if self.expressao or self.valor_anterior is not None:
                # Se já havia operador pendente, calcula antes de guardar o novo
                if self.operador and self.expressao and not self.novo_operando:
                    self._calcular()
                self.valor_anterior = float(self.expressao) if self.expressao else self.valor_anterior
                self.operador = valor
                self.novo_operando = True
            return

        if valor == "=":
            if self.operador and self.expressao:
                self._calcular()
                self.operador = None
                self.valor_anterior = None
            self.novo_operando = True
            return

        # dígitos e ponto decimal
        if valor == ".":
            if self.novo_operando:
                self.expressao = "0."
                self.novo_operando = False
            elif "." not in self.expressao:
                self.expressao += "."
            self.atualizar_visor()
            return

        # dígito numérico
        if self.novo_operando:
            self.expressao = valor      # substitui o 0 / o valor anterior
            self.novo_operando = False
        else:
            self.expressao += valor
        self.atualizar_visor()

    def _calcular(self):
        try:
            atual = float(self.expressao)
        except ValueError:
            return
        a = self.valor_anterior
        op = self.operador
        if op == "+":
            resultado = a + atual
        elif op == "-":
            resultado = a - atual
        elif op == "*":
            resultado = a * atual
        elif op == "/":
            resultado = a / atual if atual != 0 else 0
        elif op == "%":
            resultado = a % atual if atual != 0 else 0
        else:
            resultado = atual

        # formata para não mostrar .0 desnecessário
        if resultado == int(resultado):
            self.expressao = str(int(resultado))
        else:
            self.expressao = str(resultado)
        self.atualizar_visor()
        self.novo_operando = True


if __name__ == "__main__":
    app = Calculadora()
    app.mainloop()
