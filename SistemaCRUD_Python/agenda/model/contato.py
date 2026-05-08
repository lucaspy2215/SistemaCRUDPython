from datetime import date


class Contato:
    """
    Modelo de Contato — equivalente à classe Contato.java
    """

    def __init__(self, id: int = None, nome: str = None,
                 idade: int = None, data_cadastro: date = None):
        self._id = id
        self._nome = nome
        self._idade = idade
        self._data_cadastro = data_cadastro

    # --- id 
    @property
    def id(self) -> int:
        return self._id

    @id.setter
    def id(self, value: int):
        self._id = value

    # --- nome 
    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, value: str):
        self._nome = value

    # --- idade 
    @property
    def idade(self) -> int:
        return self._idade

    @idade.setter
    def idade(self, value: int):
        self._idade = value

    # --- data_cadastro 
    @property
    def data_cadastro(self) -> date:
        return self._data_cadastro

    @data_cadastro.setter
    def data_cadastro(self, value: date):
        self._data_cadastro = value

    def __repr__(self):
        return (f"Contato(id={self._id}, nome='{self._nome}', "
                f"idade={self._idade}, data_cadastro={self._data_cadastro})")
