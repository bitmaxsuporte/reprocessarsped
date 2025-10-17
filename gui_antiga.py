import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog
import os
import json
from main import main  # Importa a função main do arquivo main.py

# Função para executar o main() do main.py
def executar_main():
    # Limpa a caixa de texto
    text_box.delete(1.0, tk.END)
    
    try:
        # Executa a função main() do main.py
        main()

        # Mostra uma mensagem de sucesso na caixa de texto
        text_box.insert(tk.END, "Arquivo reprocessado na pasta!\n")
        messagebox.showinfo("Sucesso", "Sucesso! Arquivo reprocessado na pasta do app!")

    except Exception as e:
        # Mostra o erro na caixa de texto e no messagebox
        text_box.insert(tk.END, f"Erro ao executar: {str(e)}\n")
        messagebox.showerror("Erro", f"Ocorreu um erro ao executar: {str(e)}")

# Função para selecionar um arquivo txt
def selecionar_arquivo():
    caminho_arquivo = filedialog.askopenfilename(
        title="Selecione um arquivo .txt",
        filetypes=[("Arquivos de Texto", "*.txt")]
    )
    
    if caminho_arquivo:
        # Obtém o nome do arquivo
        nome_arquivo = os.path.basename(caminho_arquivo)

        # Dados a serem salvos no arquivo .json
        dados = {
            "caminho_arquivo": caminho_arquivo,
            "nome_arquivo": nome_arquivo
        }

        # Salva os dados no arquivo .json
        with open("conf.json", "w") as json_file:
            json.dump(dados, json_file, indent=4)

        # Mostra uma mensagem de sucesso
        text_box.insert(tk.END, f"Arquivo selecionado: {nome_arquivo}\n")
        messagebox.showinfo("Arquivo Selecionado", f"Arquivo '{nome_arquivo}' selecionado com sucesso!")

# Cria a janela principal
root = tk.Tk()
root.title("Reprocessar erro SPED 1300, 1310, 1320")
root.geometry("600x400")

# Adiciona o ícone personalizado
root.iconbitmap('logo.ico')  # Use o arquivo logo.ico como ícone

# Centralizar a janela
window_width = 600
window_height = 400

# Obtém a largura e altura da tela
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Calcula a posição x e y para centralizar a janela
position_x = int((screen_width / 2) - (window_width / 2))
position_y = int((screen_height / 2) - (window_height / 2))

# Define a geometria da janela para a posição centralizada
root.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")

# Cria um frame para organizar o layout
frame = tk.Frame(root)
frame.pack(padx=10, pady=10, fill="both", expand=True)

# Cria o botão "Selecionar Arquivo"
btn_selecionar = tk.Button(frame, text="Selecionar", command=selecionar_arquivo, height=2, width=15)
btn_selecionar.pack(pady=10)

# Cria o botão "Executar"
btn_executar = tk.Button(frame, text="Executar", command=executar_main, height=2, width=15)
btn_executar.pack(pady=10)

# Cria a caixa de texto para exibir o conteúdo do SQL gerado ou logs
text_box = scrolledtext.ScrolledText(frame, wrap=tk.WORD, height=15, width=70)
text_box.pack(padx=5, pady=5, fill="both", expand=True)

# Inicia o loop principal da interface gráfica
root.mainloop()
