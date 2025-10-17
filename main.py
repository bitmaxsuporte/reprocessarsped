import json

# Função para processar as linhas que começam com '|1300|'
def processar_linhas_1300(lines):
    for i in range(len(lines)):
        # Verificando se a linha começa com '|1300|'
        if lines[i].startswith('|1300|'):
            # Dividindo a linha em partes separadas pelo caractere '|'
            parts = lines[i].split('|')

            # Encontrando os índices dos valores que serão alterados
            estoque_inicio_do_dia_indice = 4
            total_entradas_indice = 5
            valor_disponivel_indice = 6  # valor disponível
            total_saida_indice = 7       # total de saída
            estoque_escritural_indice = 8  # estoque escritural
            perda_indice = 9               # perda
            ganho_indice = 10              # ganho
            fechamento_indice = 11         # fechamento (onde será gravado o valor calculado)

            # Convertendo os valores de estoque escritural, total de saída e entradas para float
            valor_disponivel = float(parts[valor_disponivel_indice].replace(',', '.'))
            total_saida = float(parts[total_saida_indice].replace(',', '.'))
            estoque_escritural = float(parts[estoque_escritural_indice].replace(',', '.'))
            total_entradas = float(parts[total_entradas_indice].replace(',', '.'))
            estoque_inicio_dia = float(parts[estoque_inicio_do_dia_indice].replace(',', '.'))

 # Condição 1: Se o valor disponível for 0
            if valor_disponivel == 0:
                valor_disponivel = estoque_inicio_dia + total_entradas

            # Condição 2: Se estoque_inicio_dia, total_entradas e valor_disponivel forem 0
            if estoque_inicio_dia == 0 and total_entradas == 0 and valor_disponivel == 0:
                valor_disponivel = estoque_escritural + total_saida
                estoque_inicio_dia = estoque_inicio_dia + total_entradas + valor_disponivel
                
            if estoque_escritural !=  valor_disponivel - total_saida: 
                if   valor_disponivel - total_saida < 0:
                     valor_disponivel =   total_saida +  estoque_escritural 
            elif estoque_escritural ==  valor_disponivel - total_saida:  
                estoque_escritural = valor_disponivel - total_saida 
                
            if  valor_disponivel != estoque_inicio_dia + total_entradas:
                if valor_disponivel - (estoque_inicio_dia + total_entradas) < 0:
                    estoque_inicio_dia = estoque_inicio_dia + ((valor_disponivel - (estoque_inicio_dia + total_entradas)) * -1)
                elif valor_disponivel - (estoque_inicio_dia + total_entradas) > 0:
                    estoque_inicio_dia = estoque_inicio_dia + (valor_disponivel - (estoque_inicio_dia + total_entradas))
                
                      

            # Atualizando os valores no arquivo
            parts[valor_disponivel_indice] = '{:.3f}'.format(valor_disponivel).replace('.', ',')
            parts[estoque_inicio_do_dia_indice] = '{:.3f}'.format(estoque_inicio_dia).replace('.', ',')
            parts[estoque_escritural_indice] = '{:.3f}'.format(estoque_escritural).replace('.', ',')

            # Calculando os outros valores normalmente (perda, ganho e fechamento)
            perda = float(parts[perda_indice].replace(',', '.'))
            ganho = float(parts[ganho_indice].replace(',', '.'))

            fechamento = estoque_escritural - perda + ganho
            parts[fechamento_indice] = '{:.3f}'.format(fechamento).replace('.', ',')

            # Unindo as partes novamente em uma linha
            lines[i] = '|'.join(parts)

    return lines

# Função para processar as linhas que começam com '|1300|'
def processar_linhas_1310(lines):
    for i in range(len(lines)):
        # Verificando se a linha começa com '|1300|'
        if lines[i].startswith('|1310|'):
            # Dividindo a linha em partes separadas pelo caractere '|'
            parts = lines[i].split('|')


            # Encontrando os índices dos valores que serão alterados
            estoque_inicio_do_dia_indice = 3
            total_entradas_indice = 4
            valor_disponivel_indice = 5  # valor disponível
            total_saida_indice =    6    # total de saída
            estoque_escritural_indice = 7  # estoque escritural ok
            perda_indice =  8             # perda
            ganho_indice =    9           # ganho
            fechamento_indice = 10         # fechamento (onde será gravado o valor calculado) ok
            
          # Convertendo os valores de estoque escritural, total de saída e entradas para float
            valor_disponivel = float(parts[valor_disponivel_indice].replace(',', '.'))
            total_saida = float(parts[total_saida_indice].replace(',', '.'))
            estoque_escritural = float(parts[estoque_escritural_indice].replace(',', '.'))
            total_entradas = float(parts[total_entradas_indice].replace(',', '.'))
            estoque_inicio_dia = float(parts[estoque_inicio_do_dia_indice].replace(',', '.'))

            # Condição 1: Se o valor disponível for 0
            if valor_disponivel == 0:
                valor_disponivel = estoque_inicio_dia + total_entradas

            # Condição 2: Se estoque_inicio_dia, total_entradas e valor_disponivel forem 0
            if estoque_inicio_dia == 0 and total_entradas == 0 and valor_disponivel == 0:
                valor_disponivel = estoque_escritural + total_saida
                estoque_inicio_dia = estoque_inicio_dia + total_entradas + valor_disponivel
                
            if estoque_escritural !=  valor_disponivel - total_saida: 
                if   valor_disponivel - total_saida < 0:
                     valor_disponivel =   total_saida +  estoque_escritural 
            elif estoque_escritural ==  valor_disponivel - total_saida:  
                estoque_escritural = valor_disponivel - total_saida 
                
            if  valor_disponivel != estoque_inicio_dia + total_entradas:
                if valor_disponivel - (estoque_inicio_dia + total_entradas) < 0:
                    estoque_inicio_dia = estoque_inicio_dia + ((valor_disponivel - (estoque_inicio_dia + total_entradas)) * -1)
                elif valor_disponivel - (estoque_inicio_dia + total_entradas) > 0:
                    estoque_inicio_dia = estoque_inicio_dia + (valor_disponivel - (estoque_inicio_dia + total_entradas))
                        
                                    

            # Atualizando os valores no arquivo
            parts[valor_disponivel_indice] = '{:.3f}'.format(valor_disponivel).replace('.', ',')
            parts[estoque_inicio_do_dia_indice] = '{:.3f}'.format(estoque_inicio_dia).replace('.', ',')
            parts[estoque_escritural_indice] = '{:.3f}'.format(estoque_escritural).replace('.', ',')

            # Calculando os outros valores normalmente (perda, ganho e fechamento)
            perda = float(parts[perda_indice].replace(',', '.'))
            ganho = float(parts[ganho_indice].replace(',', '.'))

            fechamento = estoque_escritural - perda + ganho
            parts[fechamento_indice] = '{:.3f}'.format(fechamento).replace('.', ',')

            # Unindo as partes novamente em uma linha
            lines[i] = '|'.join(parts)

    return lines


    return lines
# Função para processar as linhas que começam com '|1310|'
def processar_linhas_1320(lines):
    for i in range(len(lines)):
        # Verificando se a linha começa com '|1320|'
        if lines[i].startswith('|1320|'):
            # Dividindo a linha em partes separadas pelo caractere '|'
            parts = lines[i].split('|')

            # Encontrando os índices dos valores que serão alterados
            primeiro_indice = 8  # leitura final
            segundo_indice = 9   # leitura inicial
            terceiro_indice = 10 # aferição
            quarto_indice = 11   # venda bico em litros

            # Convertendo os valores para float
            valor1 = float(parts[primeiro_indice].replace(',', '.'))
            valor2 = float(parts[segundo_indice].replace(',', '.'))
            valor3 = float(parts[terceiro_indice].replace(',', '.'))

            # Calculando a diferença correta do final - inicial
            subtracao = valor1 - valor2
            # Resultado anterior - aferição
            diferenca = subtracao - valor3

            # Convertendo a diferença de volta para string e substituindo na linha
            parts[quarto_indice] = '{:.3f}'.format(diferenca).replace('.', ',')

            # Imprimindo o valor encontrado e a linha após a operação (apenas para debug, pode ser removido)
            print("Valor encontrado:", diferenca)
            print("Linha após operação:", '|'.join(parts))

            # Unindo as partes novamente em uma linha
            lines[i] = '|'.join(parts)

    return lines

# Função principal para executar as operações usando o caminho do JSON
def main():
    # Lendo o arquivo JSON para obter o caminho do arquivo .txt
    with open('conf.json', 'r') as json_file:
        dados = json.load(json_file)
        caminho_arquivo = dados['caminho_arquivo']
        nome_arquivo = dados['nome_arquivo']

    # Abrindo o arquivo base.txt para leitura
    with open(caminho_arquivo, 'r') as file:
        lines = file.readlines()


    # Gerando o nome do arquivo de saída com o sufixo 'novo'
    novo_nome_arquivo = nome_arquivo.replace('.txt', '_novo.txt')

    # Escrevendo as linhas alteradas de volta para o arquivo de saída
    with open(novo_nome_arquivo, 'w') as file:
                # Processando as linhas que começam com '|1300|' e salvando as alterações no log
        lines = processar_linhas_1300(lines)
        lines = processar_linhas_1310(lines,)

        # Processando as linhas que começam com '|1320|' após o processamento das linhas '|1300|'
        lines = processar_linhas_1320(lines)
        
        file.writelines(lines)

    print(f"Valores alterados com sucesso! Verifique o arquivo '{novo_nome_arquivo}' para os detalhes.")

# Executar a função principal
if __name__ == "__main__":
    main()