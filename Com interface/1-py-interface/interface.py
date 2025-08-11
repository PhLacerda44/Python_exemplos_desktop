import tkinter as tk

def mostrar_mensagem():
    # Obter o texto de caixa de texto
    texto = caixa_texto.get()
    # Atualizar o texto de rótulo com o texto da caixa
    label_resultado.config(text=texto)

    #criar a janela principal
    janela = tk.Tk()
    janela.title("Exemplo de Interface")
    janela.geometry("400x150")

    #criar uma caixa de entrada
    caixa_texto = tk.Entry(janela, width=60)
    caixa_texto.pack(pady=10)

    #Criar botão
    botao =tk.Button(janela, text="mostrar texto",command=mostrar_mensagem)
    botao.pack(pady=5)

    #criar um rótulo para mostrar o resultado
    label_resultado = tk.Label(janela,text="")
    label_resultado.pack(pady=10)

    #executar
    janela.mainloop()



