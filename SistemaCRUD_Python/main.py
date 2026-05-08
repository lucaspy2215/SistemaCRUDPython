"""
main.py — equivalente ao Main.java
Demonstra as operações CRUD: salvar, listar, atualizar e deletar contatos.
"""

from datetime import date

from agenda.dao.contato_dao import ContatoDAO
from agenda.model.contato import Contato


def main():
    contato_dao = ContatoDAO()

    # ------------------------------------------------------------------ #
    # CREATE — salvar um novo contato                                     #
    # ------------------------------------------------------------------ #
    contato = Contato(
        nome="Lucas Rocha",
        idade=24,
        data_cadastro=date.today(),
    )
    contato_dao.save(contato)

    # ------------------------------------------------------------------ #
    # DELETE — remover por id (descomente para usar)                      #
    # ------------------------------------------------------------------ #
    # contato_dao.delete_by_id(4)

    # ------------------------------------------------------------------ #
    # UPDATE — atualizar um contato existente (descomente para usar)      #
    # ------------------------------------------------------------------ #
    # c1 = Contato(
    #     id=2,
    #     nome="Eduarda Araujo",
    #     idade=20,
    #     data_cadastro=date.today(),
    # )
    # contato_dao.update(c1)

    # ------------------------------------------------------------------ #
    # READ — listar todos os contatos                                     #
    # ------------------------------------------------------------------ #
    print("\n--- Lista de Contatos ---")
    for c in contato_dao.get_contatos():
        print(f"Contato: {c.nome}")


if __name__ == "__main__":
    main()
