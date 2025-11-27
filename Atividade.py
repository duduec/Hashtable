class HashTable:
    def __init__(self, size=31) -> None:
        # definindo tamanho da tabela hash.
        # caso não passe nada quando criar a HashTable, o size padrão vai ser 31.
        self.size = size

        # criando a tabela em si.
        # lista com 'size' posições, e em cada posição eu coloco uma lista vazia.
        # cada lista interna é um "bucket", onde vou guardar (chave, valor) -> isso é o chaining.
        self.table = [[] for _ in range(size)]

        # começo contando colisões em 0.
        # toda vez que eu inserir algo em um índice que já tiver elemento, eu aumento isso.
        self.collisions = 0

    def _hash(self, key: str) -> int:
        """
        Função de hash própria para strings (nomes).

        - Converte o nome para minúsculo.
        - Ignora espaços.
        - Para cada caractere:
            char_valor = ord(char)       # código Unicode da letra
            h = h * PRIME + char_valor   # combina com número primo
        - No final, faz h % self.size para obter o índice.
        """
        # escolho o número primo que vou usar na função de hash.
        # ele serve pra "espalhar" melhor os valores.
        PRIME = 131

        # começo meu acumulador h em 0. ele aumenta ao longo do loop.
        h = 0

        # garanto que a key é string e coloco tudo em minúsculo,
        # pra não diferenciar "João" de "joão".
        key = str(key).lower()

        # percorro cada caractere do nome.
        for char in key:
            # se for espaço, eu pulo (não conto espaço no hash).
            if char == " ":
                continue  # não considerar espaços

            # pego o código numérico (Unicode) da letra.
            char_valor = ord(char)

            # essa é a fórmula principal da hash:
            # multiplico h pelo PRIME e somo o valor da letra.
            # isso faz a ordem das letras importar e dá um número grande no final.
            h = h * PRIME + char_valor

        # no final, faço módulo pelo tamanho da tabela.
        # isso garante que o índice fique entre 0 e self.size - 1.
        return h % self.size
    
    def insert(self, key: str, value):
        """
        Insere (key, value) na tabela.
        - key: nome do cliente (string)
        - value: qualquer dado associado (ex: dict)
        """
        # primeiro, calculo o índice da tabela usando a função de hash.
        index = self._hash(key)

        # pego o bucket correspondente ao índice.
        bucket = self.table[index]

        # verifico se a chave já existe no bucket.
        for i, (k, v) in enumerate(bucket):
            if k == key:
                # se a chave já existe, atualizo o valor.
                bucket[i] = (key, value)
                return

        # se cheguei aqui, é porque a chave não existe no bucket.
        # se o bucket já tiver elementos, isso é uma colisão.
        if bucket:
            self.collisions += 1

        # insiro o novo (key, value) no bucket.
        bucket.append((key, value))

        # retorno o índice onde foi inserido.
        return index
    
    def load_factor(self) -> float:
        """
        Calcula o load factor da tabela hash.
        Load factor = número de elementos / tamanho da tabela
        """
        total = sum(len(bucket) for bucket in self.table)

        # o load factor é total_de_elementos dividido pelo tamanho da tabela.
        return total / self.size
    
    def show_distribution(self):
        """Mostra índice -> lista de nomes armazenados naquele índice."""
        print("\nDistribuição na tabela hash (índice -> [nomes]):")
        # aqui eu percorro cada posição (índice) da tabela.
        for i, bucket in enumerate(self.table):
            # só mostro os índices que têm alguma coisa dentro.
            if bucket:
                # pego só as chaves (nomes) de cada bucket, ignorando os values.
                nomes = [k for (k, _) in bucket]
                # mostro o índice e a lista de nomes que caíram ali.
                print(f"{i:2d} -> {nomes}")


# esse bloco só roda se o arquivo for executado diretamente (e não importado como módulo).
if __name__ == "__main__":
    # aqui eu crio a lista de nomes de teste, com acentos e nomes semelhantes.
    nomes = [
        "João",
        "João Silva",
        "Ana Clara",
        "Ana Cláudia",
        "Andressa",
        "André",
        "Roberta",
        "Roberto",
        "Mariana",
        "Karl",
        "Marcos",
        "Marcus",
        "Pablo",
        "Pabllo",
        "Manuela",
        "Lucas",
        "Joana",
        "Luis",
        "Tania", 
        "Anita",
        "Gustavo",
        "Gustava",
        "Fernanda",
        "Fernando",
        "Camila",
        "Vigor",
        "Äna",
        "Ane",
        "Anne",
        "Anna",
        "Anã",
        "Anaa"
    ]

    # aqui eu crio uma instância da HashTable com tamanho 31.
    # poderia chamar só HashTable(), porque o default já é 31.
    ht = HashTable()

    print("ÍNDICE GERADO PARA CADA NOME:")
    print("-" * 40)

    # para cada nome da lista, eu insiro na hash
    # e já imprimo o índice onde ele foi parar.
    for nome in nomes:
        idx = ht.insert(nome, {"nome": nome})
        # {nome:12s} é só pra alinhar o texto em 12 caracteres, pra ficar bonitinho.
        print(f"{nome:12s} -> índice {idx}")

    # aqui eu mostro como os nomes ficaram distribuídos na tabela.
    ht.show_distribution()

    print("\nESTATÍSTICAS:")
    # total de elementos é simplesmente o tamanho da lista de nomes.
    total_elementos = len(nomes)
    print(f"Total de elementos inseridos: {total_elementos}")
    # aqui eu mostro o tamanho da tabela (N).
    print(f"Tamanho da tabela (N):        {ht.size}")
    # aqui eu calculo e mostro o load factor com 2 casas decimais.
    print(f"Load factor (α):              {ht.load_factor():.2f}")
    # aqui eu mostro quantas colisões aconteceram durante as inserções.
    print(f"Número de colisões:           {ht.collisions}")
