# GRUPO: P12H

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys

# Ler a base de dados (livros.txt) 
def carregar_livros(biblioteca="livros.txt"):
    livros = {}
    try:
        with open(biblioteca, mode='r', encoding='utf-8') as f:
            linhas = f.readlines()
            if not linhas:
                return livros
            
            # Ignorar a primeira linha (cabeçalho)
            for num_linha, linha in enumerate(linhas[1:], start=2):
                linha = linha.strip()
                if not linha:
                    continue  # Ignorar linhas vazias
                
                partes = linha.split(';')
                if len(partes) != 6:
                    print(f"Aviso: Linha {num_linha} com formato inválido ignorada.")
                    continue
                
                codigo, titulo, autor, genero, preco_str, stock_str = partes
                
                try:
                    preco = float(preco_str.replace(',', '.'))
                    stock = int(stock_str)
                except ValueError:
                    print(f"Aviso: Erro ao converter preço ou stock na linha {num_linha}.")
                    continue
                
                livros[codigo.strip()] = {
                    "codigo": codigo.strip(),
                    "titulo": titulo.strip(),
                    "autor": autor.strip(),
                    "genero": genero.strip(),
                    "preco": preco,
                    "stock": stock
                }
                
    except FileNotFoundError:
        print(f"Erro: O ficheiro '{biblioteca}' não foi encontrado.")
        
    return livros

# Fazer o Menu
def mostrar_menu():
    print("\n" + "=" * 45)
    print("          LIVRARIA ONLINE - MENU PRINCIPAL")
    print("=" * 45)
    print("1. Consultar livros disponíveis")
    print("2. Adicionar livros ao carrinho de compras")
    print("3. Consultar o carrinho de compras")
    print("4. Ver promoções / descontos atuais")
    print("5. Pagar e emitir fatura")
    print("6. Sair (Terminar e guardar stock)")
    print("-" * 45)

# Opção Mostrar Livros
def consultar_livros(livros):
    print("\n--- CONSULTAR LIVROS DISPONÍVEIS ---")
    print("1. Ver todos os livros")
    print("2. Filtrar por género literário")
    print("3. Filtrar por autor")
    print("4. Ver apenas livros com stock disponível (> 0)")
    
    opcao_filtro = input("Escolha uma opção de consulta (1-4): ").strip()
    
    resultados = []
    
    if opcao_filtro == "1":
        resultados = list(livros.values())
        
    elif opcao_filtro == "2":
        generos_disponiveis = sorted(list(set(l['genero'] for l in livros.values())))
        print(f"\nGéneros disponíveis: {', '.join(generos_disponiveis)}")
        pesquisa = input("Indique o género literário: ").strip().lower()
        
        resultados = [l for l in livros.values() if pesquisa in l['genero'].lower()]
        
    elif opcao_filtro == "3":
        pesquisa = input("Indique o nome (ou parte do nome) do autor: ").strip().lower()
        resultados = [l for l in livros.values() if pesquisa in l['autor'].lower()]
        
    elif opcao_filtro == "4":
        resultados = [l for l in livros.values() if l['stock'] > 0]
        
    else:
        print("\nOpção inválida!")
        return

    if not resultados:
        print("\nNenhum livro encontrado com os critérios indicados.")
    else:
        print(f"\nEncontrados {len(resultados)} livro(s):")
        print("-" * 95)
        print(f"{'Cód':<6} | {'Título':<35} | {'Autor':<25} | {'Género':<12} | {'Preço':<6} | {'Stock'}")
        print("-" * 95)
        for l in resultados:
            print(f"{l['codigo']:<6} | {l['titulo']:<35} | {l['autor']:<25} | {l['genero']:<12} | {l['preco']:>5.2f}€ | {l['stock']:<5}")
        print("-" * 95)

# Adicionar carrinho
carrinho = {}
def adicionar_ao_carrinho(livros, carrinho):
    print("\n--- ADICIONAR LIVROS AO CARRINHO ---")
    
    codigo = input("Indique o código do livro (ex: L001): ").strip()
    
    if codigo not in livros:
        print("Erro: O código do livro não existe na base de dados.")
        return

    livro = livros[codigo]
    print(f"Livro selecionado: '{livro['titulo']}' de {livro['autor']} (Stock disponível: {livro['stock']})")

    try:
        quantidade_str = input("Indique a quantidade pretendida: ").strip()
        quantidade = int(quantidade_str)
        if quantidade <= 0:
            print("Erro: A quantidade deve ser um número inteiro positivo.")
            return
    except ValueError:
        print("Erro: Quantidade inválida. Deve introduzir um número inteiro.")
        return

    quantidade_atual_carrinho = carrinho.get(codigo, 0)
    quantidade_total_pedida = quantidade_atual_carrinho + quantidade

    if quantidade_total_pedida > livro['stock']:
        print(f"Erro: Stock insuficiente! Tem {quantidade_atual_carrinho} no carrinho. O stock máximo é {livro['stock']}.")
        return

    carrinho[codigo] = quantidade_total_pedida
    print(f"Sucesso! Adicionado(s) {quantidade} exemplar(es) de '{livro['titulo']}' ao carrinho.")

# Ler promocoes
def carregar_promocoes(ficheiro="promocoes.txt"):
    promocoes = {}
    try:
        with open(ficheiro, mode='r', encoding='utf-8') as f:
            linhas = f.readlines()
            if not linhas:
                return promocoes
            
            # Ignorar a primeira linha (cabeçalho)
            for num_linha, linha in enumerate(linhas[1:], start=2):
                linha = linha.strip()
                if not linha:
                    continue
                
                partes = linha.split(';')
                if len(partes) != 2:
                    continue
                
                genero, desconto_str = partes
                try:
                    desconto = float(desconto_str.replace(',', '.'))
                    promocoes[genero.strip().lower()] = desconto
                except ValueError:
                    continue
    except FileNotFoundError:
        pass
        
    return promocoes


# Ver promocoes atuais
def consultar_promocoes(promocoes):
    print("\n--- PROMOÇÕES E DESCONTOS ATUAIS ---")
    
    if not promocoes:
        print("Não existem promoções carregadas.")
        return

    print(f"{'Género Literário':<25} | {'Desconto'}")
    print("-" * 40)
    for genero, desconto in promocoes.items():
        # Capitalizar o género para ficar bonito na apresentação
        print(f"{genero.capitalize():<25} | {desconto:>5.1f}%")
    print("-" * 40)


# Ver carrinho
def consultar_carrinho(carrinho, livros, promocoes):
    print("\n--- CONSULTAR CARRINHO DE COMPRAS ---")
    
    if not carrinho:
        print("O seu carrinho está vazio.")
        return

    print(f"{'Título':<30} | {'Qtd':<3} | {'Preço Unit':<10} | {'Desc.':<6} | {'Subtotal'}")
    print("-" * 70)
    
    total_bruto = 0
    total_descontos = 0
    
    for codigo, qtd in carrinho.items():
        livro = livros[codigo]
        preco_unit = livro['preco']
        subtotal_bruto = qtd * preco_unit
        total_bruto += subtotal_bruto
        
        # Verificar o desconto aplicável ao género do livro
        genero_livro = livro['genero'].strip().lower()
        percentagem_desconto = promocoes.get(genero_livro, 0.0)
        
        valor_desconto = subtotal_bruto * (percentagem_desconto / 100)
        total_descontos += valor_desconto
        subtotal_final = subtotal_bruto - valor_desconto
        
        print(f"{livro['titulo']:<30} | {qtd:<3} | {preco_unit:>8.2f}€ | {percentagem_desconto:>5.1f}% | {subtotal_final:>7.2f}€")
        
    total_geral = total_bruto - total_descontos
    
    print("-" * 70)
    print(f"Total Bruto: {total_bruto:>52.2f}€")
    print(f"Total Descontos: {total_descontos:>48.2f}€")
    print(f"TOTAL A PAGAR: {total_geral:>48.2f}€")
    print("-" * 70)

#Fatura
def pagar_e_faturar(carrinho, livros, promocoes):
    print("\n" + "=" * 90)
    print("                          FATURA / TALÃO DE COMPRA")
    print("=" * 90)
    
    if not carrinho:
        print("O seu carrinho está vazio. Não há compras para pagar.")
        print("=" * 90)
        return

    #Organizar carrinho por genero
    itens_por_genero = {}
    
    for codigo, qtd in carrinho.items():
        livro = livros[codigo]
        genero = livro['genero'].strip()
        if genero not in itens_por_genero:
            itens_por_genero[genero] = []
        itens_por_genero[genero].append((codigo, livro, qtd))

    total_bruto = 0
    total_descontos = 0
    itens_comprados = []

    for genero, itens in sorted(itens_por_genero.items()):
        print(f"\n[GÉNERO: {genero.upper()}]")
        print(f"{'Título':<28} | {'Autor':<20} | {'Qtd':<3} | {'Preço Unit':<10} | {'Desc. (€)':<10} | {'Subtotal'}")
        print("-" * 90)
        
        for codigo, livro, qtd in itens:
            preco_unit = livro['preco']
            subtotal_bruto = qtd * preco_unit
            total_bruto += subtotal_bruto
            
            #Calcular desconto
            percentagem_desconto = promocoes.get(genero.lower(), 0.0)
            valor_desconto_item = subtotal_bruto * (percentagem_desconto / 100)
            total_descontos += valor_desconto_item
            subtotal_final = subtotal_bruto - valor_desconto_item
            
            print(f"{livro['titulo']:<28} | {livro['autor']:<20} | {qtd:<3} | {preco_unit:>8.2f}€ | {valor_desconto_item:>8.2f}€ | {subtotal_final:>7.2f}€")
            
            itens_comprados.append((codigo, qtd))

    total_geral = total_bruto - total_descontos
    
    print("=" * 90)
    print(f"Total Bruto: {total_bruto:>75.2f}€")
    print(f"Total Descontos: {total_descontos:>71.2f}€")
    print(f"TOTAL A PAGAR: {total_geral:>71.2f}€")
    print("=" * 90)
    
    # Atualizar stock
    for codigo, qtd in itens_comprados:
        livros[codigo]['stock'] -= qtd
        
    # Esvaziar o carrinho
    carrinho.clear()
    print("Pagamento efetuado com sucesso! O stock foi atualizado e o carrinho foi esvaziado.\n")
   
#Guardar stock atualizado
def guardar_stock(ficheiro, livros):
    try:
        with open(ficheiro, mode='w', encoding='utf-8') as f:
            f.write("codigo;titulo;autor;genero;preco;stock\n")
            
            for l in livros.values():
                preco_formatado = f"{l['preco']:.2f}".replace('.', ',')
                f.write(f"{l['codigo']};{l['titulo']};{l['autor']};{l['genero']};{preco_formatado};{l['stock']}\n")
                
    except IOError:
        print(f"Erro ao guardar os dados no ficheiro '{ficheiro}'.")

def main():
    # Verificar se foi passado um ficheiro alternativo como argumento na linha de comando
    ficheiro_livros = sys.argv[1] if len(sys.argv) > 1 else "livros.txt"
    promocoes = carregar_promocoes("promocoes.txt")
    
    livros = carregar_livros(ficheiro_livros)
    
    if not livros:
        print("Nenhum livro carregado. A terminar programa.")
        return

    print(f"Foram carregados {len(livros)} livros da base de dados.")

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção (1-6): ").strip()
        
        if opcao == "1":
            consultar_livros(livros)
                 
        elif opcao == "2":
            adicionar_ao_carrinho(livros, carrinho)
            
        elif opcao == "3":
            consultar_carrinho(carrinho, livros, promocoes)
            
        elif opcao == "4":
            consultar_promocoes(promocoes)
            
        elif opcao == "5":
            pagar_e_faturar(carrinho, livros, promocoes)
            
        elif opcao == "6":
            guardar_stock(ficheiro_livros, livros)
            print("\nA guardar stock e a terminar o programa. Até breve!")
            break
            
        else:
            print("\nOpção inválida! Por favor, escolha um número entre 1 e 6.")

if __name__ == "__main__":
    main()