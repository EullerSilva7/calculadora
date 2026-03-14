import tkinter as tk
import math

FUNDO = "#121212"
NUMERO = "#2a2a2a"
OPERADOR = "#ff9f0a"
APAGAR = "#ff453a"
TEXTO = "#ffffff"

primeiro_numero = None
operador = None
novo_numero = False
historico = []

def teclado(event):
    tecla = event.keysym
    char = event.char

    if char.isdigit():
        clicar(char)
    elif char in "+-*/":
        definir_operador(char)
    elif char == ".":
        clicar(".")
    elif tecla == "Return":
        calcular()
    elif tecla == "BackSpace":
        apagar()
    elif tecla == "Escape":
        limpar()


def formatar_numero(valor):
    if float(valor).is_integer():
        return str(int(valor))
    return str(round(valor, 2))


def animar_botao(botao, cor_original):
    botao.config(bg="#555555")
    janela.after(120, lambda: botao.config(bg=cor_original))


def hover_on(e):
    e.widget["bg"] = "#3a3a3a"


def hover_off(e, cor):
    e.widget["bg"] = cor


def clicar(valor):
    global novo_numero

    if valor == "." and "." in entrada.get():
        return

    if novo_numero:
        entrada.delete(0, tk.END)
        novo_numero = False

    entrada.insert(tk.END, str(valor))


def limpar():
    global primeiro_numero, operador, novo_numero

    entrada.delete(0, tk.END)
    label_operacao.config(text="")
    primeiro_numero = None
    operador = None
    novo_numero = False


def apagar():
    texto = entrada.get()
    entrada.delete(0, tk.END)
    entrada.insert(0, texto[:-1])


def definir_operador(op):
    global primeiro_numero, operador, novo_numero

    try:
        valor_atual = float(entrada.get())

        primeiro_numero = valor_atual
        operador = op
        novo_numero = True

        label_operacao.config(text=f"{formatar_numero(primeiro_numero)} {operador}")

    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")


def calcular():
    global primeiro_numero, operador, novo_numero

    try:
        segundo = float(entrada.get())

        if operador == "+":
            resultado = primeiro_numero + segundo
        elif operador == "-":
            resultado = primeiro_numero - segundo
        elif operador == "*":
            resultado = primeiro_numero * segundo
        elif operador == "/":
            if segundo == 0:
                raise ZeroDivisionError
            resultado = primeiro_numero / segundo
        else:
            return

        texto_hist = f"{formatar_numero(primeiro_numero)} {operador} {formatar_numero(segundo)} = {formatar_numero(resultado)}"

        historico.append(texto_hist)
        lista_historico.insert(tk.END, texto_hist)

        entrada.delete(0, tk.END)
        entrada.insert(0, formatar_numero(resultado))

        label_operacao.config(text="")

        primeiro_numero = resultado
        operador = None
        novo_numero = True

    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")


def porcentagem():
    global novo_numero

    try:
        valor = float(entrada.get())
        valor /= 100

        entrada.delete(0, tk.END)
        entrada.insert(0, formatar_numero(valor))

        novo_numero = True
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")


def inverter_sinal():
    valor = entrada.get()

    if valor.startswith("-"):
        valor = valor[1:]
    elif valor:
        valor = "-" + valor

    entrada.delete(0, tk.END)
    entrada.insert(0, valor)

janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("360x640")
janela.configure(bg=FUNDO)
janela.bind("<Key>", teclado)

# centralizar janela
janela.update_idletasks()
x = (janela.winfo_screenwidth() // 2) - (360 // 2)
y = (janela.winfo_screenheight() // 2) - (640 // 2)
janela.geometry(f"+{x}+{y}")

frame_display = tk.Frame(janela, bg=FUNDO)
frame_display.pack(fill="x")

label_operacao = tk.Label(
    frame_display,
    text="",
    anchor="e",
    bg=FUNDO,
    fg="#888888",
    font=("Segoe UI", 14)
)

label_operacao.pack(fill="x", padx=16, pady=(10,0))

entrada = tk.Entry(
    frame_display,
    font=("Segoe UI Semibold", 36),
    bg=FUNDO,
    fg=TEXTO,
    insertbackground=TEXTO,
    justify="right",
    bd=0
)

entrada.pack(fill="both", padx=16, pady=(0,10))

tk.Frame(janela, bg="#333333", height=1).pack(fill="x", padx=10, pady=10)

frame_hist = tk.Frame(janela, bg=FUNDO)
frame_hist.pack(fill="both", expand=True)

scroll = tk.Scrollbar(frame_hist)

lista_historico = tk.Listbox(
    frame_hist,
    bg=FUNDO,
    fg="#aaaaaa",
    font=("Segoe UI", 10),
    bd=0,
    highlightthickness=0,
    yscrollcommand=scroll.set
)

scroll.config(command=lista_historico.yview)
scroll.pack(side="right", fill="y")
lista_historico.pack(fill="both", expand=True, padx=16)

frame = tk.Frame(janela, bg=FUNDO)
frame.pack(fill="both", expand=True, padx=10, pady=10)

for i in range(4):
    frame.columnconfigure(i, weight=1)

for i in range(6):
    frame.rowconfigure(i, weight=1)

botoes = [
    ("⌫", APAGAR, apagar), ("±", OPERADOR, inverter_sinal), ("%", OPERADOR, porcentagem), ("/", OPERADOR, lambda: definir_operador("/")),
    ("7", NUMERO, lambda: clicar("7")), ("8", NUMERO, lambda: clicar("8")), ("9", NUMERO, lambda: clicar("9")), ("*", OPERADOR, lambda: definir_operador("*")),
    ("4", NUMERO, lambda: clicar("4")), ("5", NUMERO, lambda: clicar("5")), ("6", NUMERO, lambda: clicar("6")), ("-", OPERADOR, lambda: definir_operador("-")),
    ("1", NUMERO, lambda: clicar("1")), ("2", NUMERO, lambda: clicar("2")), ("3", NUMERO, lambda: clicar("3")), ("+", OPERADOR, lambda: definir_operador("+")),
    ("0", NUMERO, lambda: clicar("0")), (".", NUMERO, lambda: clicar(".")), ("=", OPERADOR, calcular)
]

linha = 0
coluna = 0

for texto, cor, comando in botoes:

    colspan = 2 if texto == "=" else 1

    btn = tk.Button(
        frame,
        text=texto,
        bg=cor,
        fg=TEXTO,
        font=("Segoe UI Semibold", 16),
        bd=0,
        relief="flat",
        activebackground="#555555",
        cursor="hand2"
    )

    btn.config(
        command=lambda b=btn, c=cor, cmd=comando: (
            animar_botao(b, c),
            cmd()
        )
    )

    btn.bind("<Enter>", hover_on)
    btn.bind("<Leave>", lambda e, c=cor: hover_off(e, c))

    btn.grid(
        row=linha,
        column=coluna,
        columnspan=colspan,
        sticky="nsew",
        padx=6,
        pady=6
    )

    coluna += colspan

    if coluna >= 4:
        coluna = 0
        linha += 1

tk.Button(
    janela,
    text="C",
    bg=APAGAR,
    fg=TEXTO,
    font=("Segoe UI", 14),
    bd=0,
    relief="flat",
    cursor="hand2",
    command=limpar
).pack(fill="x", padx=16, pady=10)

janela.mainloop()