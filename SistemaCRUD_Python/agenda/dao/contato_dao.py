from datetime import date
from typing import List

from agenda.factory.connection_factory import ConnectionFactory
from agenda.model.contato import Contato


class ContatoDAO:
    """
    DAO de Contato — equivalente ao ContatoDAO.java
    Implementa as quatro operações CRUD:
      C: CREATE  → save()
      R: READ    → get_contatos()
      U: UPDATE  → update()
      D: DELETE  → delete_by_id()
    """

    # ------------------------------------------------------------------ #
    # CREATE                                                               #
    # ------------------------------------------------------------------ #
    def save(self, contato: Contato) -> None:
        """Insere um novo contato no banco de dados."""
        sql = "INSERT INTO contatos (nome, idade, datacadastro) VALUES (%s, %s, %s)"

        conn = None
        cursor = None
        try:
            conn = ConnectionFactory.create_connection()
            cursor = conn.cursor()

            cursor.execute(sql, (
                contato.nome,
                contato.idade,
                contato.data_cadastro,
            ))
            conn.commit()
            print("Contato Salvo com Sucesso!!")

        except Exception as e:
            print(f"Erro ao salvar contato: {e}")
            if conn:
                conn.rollback()
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()



    def update(self, contato: Contato) -> None:
        """Atualiza os dados de um contato existente (identificado pelo id)."""
        sql = (
            "UPDATE contatos "
            "SET nome = %s, idade = %s, datacadastro = %s "
            "WHERE id = %s"
        )

        conn = None
        cursor = None
        try:
            conn = ConnectionFactory.create_connection()
            cursor = conn.cursor()

            cursor.execute(sql, (
                contato.nome,
                contato.idade,
                contato.data_cadastro,
                contato.id,
            ))
            conn.commit()
            print("Contato Atualizado com Sucesso!!")

        except Exception as e:
            print(f"Erro ao atualizar contato: {e}")
            if conn:
                conn.rollback()
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()



    def delete_by_id(self, id: int) -> None:
        """Remove um contato pelo seu id."""
        sql = "DELETE FROM contatos WHERE id = %s"

        conn = None
        cursor = None
        try:
            conn = ConnectionFactory.create_connection()
            cursor = conn.cursor()

            cursor.execute(sql, (id,))
            conn.commit()
            print(f"Contato de id={id} removido com Sucesso!!")

        except Exception as e:
            print(f"Erro ao deletar contato: {e}")
            if conn:
                conn.rollback()
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()


    def get_contatos(self) -> List[Contato]:
        """Retorna todos os contatos cadastrados no banco de dados."""
        sql = "SELECT * FROM contatos"
        contatos: List[Contato] = []

        conn = None
        cursor = None
        try:
            conn = ConnectionFactory.create_connection()
            cursor = conn.cursor()

            cursor.execute(sql)
            rows = cursor.fetchall()

            for row in rows:
                contato = Contato(
                    id=row[0],
                    nome=row[1],
                    idade=row[2],
                    data_cadastro=row[3],   # já retorna como datetime.date
                )
                contatos.append(contato)

        except Exception as e:
            print(f"Erro ao buscar contatos: {e}")
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

        return contatos
