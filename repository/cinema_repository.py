from db.database import get_connection
from model.cinema import Cinema


class CinemaRepository:

    def salvar(self, cinema: Cinema):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO cinemas (nome, cidade, estado, endereco, capacidade) VALUES (?, ?, ?, ?, ?)",
            (cinema.nome, cinema.cidade, cinema.estado, cinema.endereco, cinema.capacidade)
        )
        conn.commit()
        cinema.id = cursor.lastrowid
        conn.close()
        return cinema

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cidade, estado, endereco, capacidade FROM cinemas")
        rows = cursor.fetchall()
        conn.close()
        return [Cinema(r[1], r[2], r[3], r[4], r[5], r[0]) for r in rows]

    def buscar_por_id(self, id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cidade, estado, endereco, capacidade FROM cinemas WHERE id = ?", (id,))
        r = cursor.fetchone()
        conn.close()
        return Cinema(r[1], r[2], r[3], r[4], r[5], r[0]) if r else None
