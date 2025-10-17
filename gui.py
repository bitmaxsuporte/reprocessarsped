import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog
import os
import json
# Importa a função main do arquivo main.py, que contém a lógica corrigida
from main import main 

# Função para executar a lógica de processamento do main.py
def executar_main():
    # Limpa a caixa de texto e informa o início do processo
    text_box.delete(1.0, tk.END)
    text_box.insert(tk.END, "Iniciando reprocessamento...\n")
    
    try:
        # Executa a função principal que contém toda a lógica de correção
        main()

        # Mostra uma mensagem de sucesso na caixa de texto e em um popup
        text_box.insert(tk.END, "Processo concluído com sucesso!\n")
        messagebox.showinfo("Sucesso", "Arquivo reprocessado e salvo na pasta do aplicativo!")

    except Exception as e:
        # Se a função main() levantar um erro, ele será capturado e exibido aqui
        text_box.insert(tk.END, f"ERRO: {str(e)}\n")
        messagebox.showerror("Erro", f"Ocorreu um erro:\n\n{str(e)}")

# Função para selecionar o arquivo .txt de entrada
def selecionar_arquivo():
    caminho_arquivo = filedialog.askopenfilename(
        title="Selecione um arquivo .txt",
        filetypes=[("Arquivos de Texto", "*.txt")]
    )
    
    if caminho_arquivo:
        nome_arquivo = os.path.basename(caminho_arquivo)
        dados = {
            "caminho_arquivo": caminho_arquivo,
            "nome_arquivo": nome_arquivo
        }

        # Salva a configuração no arquivo conf.json
        try:
            with open("conf.json", "w", encoding='utf-8') as json_file:
                json.dump(dados, json_file, indent=4)
            
            # Limpa a caixa de texto e mostra o arquivo selecionado
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END, f"Arquivo selecionado: {nome_arquivo}\n")
            messagebox.showinfo("Arquivo Selecionado", f"Arquivo '{nome_arquivo}' selecionado com sucesso!")
        
        except Exception as e:
            messagebox.showerror("Erro ao Salvar", f"Não foi possível salvar o arquivo de configuração: {e}")

# --- Configuração da Janela Principal ---
root = tk.Tk()
root.title("Reprocessar Erro SPED 1300, 1310, 1320")
root.geometry("600x400")

# Tenta carregar o ícone, mas não quebra o programa se não encontrar
try:
    root.iconbitmap('logo.ico')
except tk.TclError:
    print("Aviso: Ícone 'logo.ico' não encontrado. Usando ícone padrão.")

# Centraliza a janela na tela
window_width = 600
window_height = 400
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
position_x = int((screen_width / 2) - (window_width / 2))
position_y = int((screen_height / 2) - (window_height / 2))
root.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")
root.minsize(450, 350)

# --- Widgets da Interface ---
# Frame principal para organizar o conteúdo
main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(fill="both", expand=True)

# Frame para os botões, para que fiquem lado a lado
button_frame = tk.Frame(main_frame)
button_frame.pack(pady=10)

# Botão "Selecionar Arquivo"
btn_selecionar = tk.Button(button_frame, text="1. Selecionar Arquivo", command=selecionar_arquivo, height=2, width=20, font=("Arial", 10, "bold"))
btn_selecionar.pack(side="left", padx=10)

# Botão "Executar"
btn_executar = tk.Button(button_frame, text="2. Reprocessar", command=executar_main, height=2, width=20, font=("Arial", 10, "bold"))
btn_executar.pack(side="left", padx=10)

# Rótulo para a caixa de texto de log
log_label = tk.Label(main_frame, text="Log de Execução:")
log_label.pack(anchor="w", pady=(10, 0))

# Caixa de texto para exibir logs
text_box = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, height=15, width=70)
text_box.pack(padx=5, pady=5, fill="both", expand=True)

# Inicia o loop principal da interface
root.mainloop()

