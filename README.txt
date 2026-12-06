# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P12H
Repositório GitHub: https://github.com/Diogo-Mendes-UA/P12H


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

Não é necessário instalar nada. O programa usa apenas Python 3 e o módulo
"sys" da biblioteca padrão.

Ficheiros que devem estar na mesma pasta, a partir da qual o programa é
executado:

  - prog.py        (programa)
  - livros.txt     (base de dados de livros)
  - promocoes.txt  (descontos por género literário)

Todos os ficheiros estão em codificação UTF-8.


## Executar o programa

Execução normal (usa o ficheiro "livros.txt"):

    python3 prog.py

Execução com outro ficheiro de livros, com formato idêntico ao de livros.txt:

    python3 prog.py outro_ficheiro.txt

Quando o stock é atualizado é guardado nesse mesmo ficheiro ao sair (opção 6). O ficheiro "promocoes.txt" é
sempre lido da pasta atual.

Menu principal:

    1. Consultar livros disponíveis
    2. Adicionar livros ao carrinho de compras
    3. Consultar o carrinho de compras
    4. Ver promoções / descontos atuais
    5. Pagar e emitir fatura
    6. Sair (Terminar e guardar stock)

IMPORTANTE: o stock só é gravado em ficheiro quando se sai pela opção 6.


## Funcionalidades base

Todas as funcionalidades pedidas no enunciado foram implementadas por completo.

- Ler a base de dados de livros: IMPLEMENTADA TOTALMENTE.
  Lê livros.txt (ou o ficheiro passado na linha de comando), ignorando o
  cabeçalho. Linhas vazias são ignoradas. Linhas com número de campos errado
  ou com preço/stock inválidos são ignoradas, com um aviso que indica o número
  da linha. Se o ficheiro não existir, é mostrada uma mensagem de erro e o
  programa termina de forma controlada. Aceita preços com vírgula ou ponto
  decimal.

- Consultar livros disponíveis: IMPLEMENTADA TOTALMENTE.
  O utilizador escolhe entre diferentes modos de consulta:
    1. ver todos os livros;
    2. filtrar por género (mostra primeiro os géneros existentes);
    3. filtrar por autor;
    4. ver apenas livros com stock > 0.
  As pesquisas por género e por autor não distinguem maiúsculas de minúsculas
  e aceitam parte do texto (ex.: "saramago" ou "info"). Os resultados são
  apresentados numa tabela alinhada, com o número de livros encontrados.

- Adicionar livros ao carrinho: IMPLEMENTADA TOTALMENTE.
  Pede o código e a quantidade. Verifica se o código existe, se a quantidade é
  um inteiro positivo e se a quantidade total no carrinho (incluindo o que já
  lá estava) não ultrapassa o stock. A opção pode ser usada repetidamente, e
  adicionar o mesmo livro várias vezes soma as quantidades.

- Consultar o carrinho: IMPLEMENTADA TOTALMENTE.
  Mostra título, quantidade, preço, desconto (%) e subtotal de cada
  livro, além do total bruto, total de descontos e total a pagar. Se o carrinho
  estiver vazio, é indicado.

- Aplicar descontos por categoria: IMPLEMENTADA TOTALMENTE.
  Os descontos são lidos de promocoes.txt e aplicados automaticamente (sem
  opção de menu) sempre que se calculam totais, ou seja, no carrinho e na
  fatura. A correspondência entre género e desconto não distingue maiúsculas
  de minúsculas. Géneros sem promoção têm desconto 0. A opção 4 do menu serve
  apenas para consultar as promoções em vigor.

- Pagar e emitir fatura: IMPLEMENTADA TOTALMENTE.
  A fatura agrupa os livros por género literário (por ordem alfabética), com
  uma tabela por género que mostra título, autor, quantidade, preço unitário,
  desconto em euros e subtotal. No fim apresenta o total bruto, o total de
  descontos e o total a pagar. Depois do pagamento, o stock em memória é
  atualizado e o carrinho fica vazio. Com o carrinho vazio, é mostrada uma
  mensagem e nada é alterado.

- Terminar e guardar o stock: IMPLEMENTADA TOTALMENTE.
  A opção 6 grava o stock atualizado no ficheiro de livros usado na execução,
  com o mesmo formato (cabeçalho incluído, ";" como separador e vírgula
  decimal nos preços), pelo que pode ser carregado na execução seguinte.

- Interface e robustez: IMPLEMENTADA.
  Interface por menu numérico. São tratadas opções de menu inválidas,
  códigos inexistentes, quantidades não numéricas, zero ou negativas, stock
  insuficiente, linhas mal formatadas, ficheiro de livros inexistente e erros
  de escrita ao guardar. Se promocoes.txt não existir ou tiver linhas
  inválidas, o programa continua a funcionar, sem descontos nessas categorias.


## Funcionalidades extra

- Pesquisa flexível na consulta: o filtro por género e por autor aceita texto
  parcial e ignora maiúsculas/minúsculas.
- Lista dos géneros disponíveis apresentada antes de filtrar por género,
  gerada a partir da base de dados.
- Filtro de livros com stock disponível (opção 1.4).
- Opção de menu para consultar as promoções atuais (opção 4).
- A verificação de stock considera o que já está no carrinho, evitando exceder
  o stock ao adicionar o mesmo livro várias vezes.
- Aceita preços e descontos com vírgula ou ponto decimal nos ficheiros.


## Casos de teste

1. Arranque normal: "python3 prog.py" deve indicar "Foram carregados 50 livros".
2. Ficheiro inexistente: "python3 prog.py nao_existe.txt" deve mostrar o erro
   e terminar sem falhar.
3. Menu: escolher "9" ou "abc" deve mostrar "Opção inválida!".
4. Consulta (opção 1):
   - "1" lista os 50 livros;
   - "2" com "Informática" lista os livros dessa categoria;
   - "3" com "saramago" encontra L002, L007, L016 e L047;
   - "5" ou "x" é uma opção inválida.
5. Adicionar ao carrinho (opção 2), casos inválidos:
   - código "L999" deve dar erro (código inexistente);
   - quantidade "abc", "0" ou "-2" deve dar erro (quantidade inválida);
   - "L013" (stock 3) com quantidade 4 deve dar erro (stock insuficiente);
   - "L013" com 2, e depois "L013" com 2 outra vez, deve dar erro, porque
     o total pedido (4) excede o stock (3).
6. Descontos e total: adicionar L001 x2 (Romance, 10%) e L003 x1
   (Informática, sem desconto). Na opção 3 deve aparecer:
   Total Bruto 51.80 €, Total Descontos 2.98 €, TOTAL A PAGAR 48.82 €.
7. Fatura (opção 5): com o carrinho do ponto anterior, a fatura mostra duas
   tabelas (Informática e Romance), com os mesmos totais. Depois, a opção 3
   deve indicar carrinho vazio e a opção 1.4 deve mostrar L001 com stock 6
   e L003 com stock 9.
8. Fatura com carrinho vazio: a opção 5 deve dizer que não há compras.
9. Persistência: pagar uma compra, sair com a opção 6, voltar a executar e
   verificar que o stock se manteve (ex.: L001 com stock 6).
10. Robustez dos ficheiros: acrescentar a livros.txt uma linha com campos em
    falta ou com preço inválido (ex.: "L051;Teste;Autor;Romance;abc;3") e
    verificar que aparece um aviso e que o resto dos livros é carregado.
11. Ficheiro alternativo: copiar livros.txt para teste.txt, executar
    "python3 prog.py teste.txt", comprar, sair com a opção 6 e confirmar que
    só teste.txt foi alterado.
12. Sem promoções: renomear temporariamente promocoes.txt e verificar que o
    programa corre, sem descontos e com a opção 4 a indicar que não existem
    promoções carregadas.

Nota: os códigos de livro são sensíveis a maiúsculas (usar "L001", não "l001").