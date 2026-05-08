import mysql.connector
from mysql.connector import connection


class ConnectionFactory:
    """
    Fábrica de conexões com o MySQL — equivalente à ConnectionFactory.java
    Ajuste USERNAME, PASSWORD e DATABASE_URL conforme o seu ambiente.
    """

    USERNAME = "root"
    PASSWORD = ""
    HOST = "localhost"
    PORT = 3306          
    DATABASE = "agenda"

    @staticmethod
    def create_connection() -> connection.MySQLConnection:
        """Cria e retorna uma conexão com o banco de dados MySQL."""
        conn = mysql.connector.connect(
            host=ConnectionFactory.HOST,
            port=ConnectionFactory.PORT,
            user=ConnectionFactory.USERNAME,
            password=ConnectionFactory.PASSWORD,
            database=ConnectionFactory.DATABASE,
        )
        return conn



if __name__ == "__main__":
    try:
        conn = ConnectionFactory.create_connection()
        if conn.is_connected():
            print("Conexão obtida com sucesso!")
            conn.close()
    except Exception as e:
        print(f"Erro ao conectar: {e}")
