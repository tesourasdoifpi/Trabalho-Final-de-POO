from editora import Editora
from categoria import Categoria
from autor import Autor


class Livro:
    def __init__(
        self,
        isbn,
        titulo,
        ano,
        editora: Editora,
        quantidade_exemplares,
        preco,
        categoria: Categoria,
        autores: list
    ):
        self.isbn = isbn
        self.titulo = titulo
        self.ano = ano
        self.editora = editora
        self.quantidade_exemplares = quantidade_exemplares
        self.preco = preco
        self.categoria = categoria


        if not isinstance(autores, list):
            raise TypeError("autores deve ser uma lista de objetos Autor")

        for a in autores:
            if not isinstance(a, Autor):
                raise TypeError("Todos os autores devem ser objetos da classe Autor")

        self.autores = autores

        # associação
        self.categoria.adicionar_livro(self)

        for autor in self.autores:
            autor.adicionar_livro(self)

    def __str__(self):
        return self.titulo
    
    
class LivroDigital(Livro):
    def __init__(
        self,
        isbn,
        titulo,
        ano,
        editora,
        quantidade_exemplares,
        preco,
        categoria,
        autores,
        formato,
        tamanho_mb
    ):
        super().__init__(
            isbn, titulo, ano, editora,
            quantidade_exemplares, preco,
            categoria, autores
        )

        self.formato = formato
        self.tamanho_mb = tamanho_mb


        self.preco = self.preco * 1.20
        
        
class LivroFisico(Livro):
    def __init__(
        self,
        isbn,
        titulo,
        ano,
        editora,
        quantidade_exemplares,
        preco,
        categoria,
        autores,
        paginas,
        peso,
        altura,
        largura,
        profundidade,
        localizacao_estante
    ):
   
        if quantidade_exemplares <= 0:
            raise ValueError("Livro físico precisa ter pelo menos 1 exemplar")

        super().__init__(
            isbn, titulo, ano, editora,
            quantidade_exemplares, preco,
            categoria, autores
        )

        self.paginas = paginas
        self.peso = peso
        self.altura = altura
        self.largura = largura
        self.profundidade = profundidade
        self.localizacao_estante = localizacao_estante