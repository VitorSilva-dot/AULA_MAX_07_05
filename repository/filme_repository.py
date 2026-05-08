from db.database import get_connection
from model.filme import Filme


class FilmeRepository:

    def salvar(self, filme: Filme):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO filmes (titulo, duracao_minutos, genero, diretor, elenco) VALUES (?, ?, ?, ?, ?)",
            (filme.titulo, filme.duracao_minutos, filme.genero, filme.diretor, filme.elenco)
        )
        conn.commit()
        filme.id = cursor.lastrowid
        conn.close()
        return filme

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, titulo, duracao_minutos, genero, diretor, elenco FROM filmes")
        rows = cursor.fetchall()
        conn.close()
        return [Filme(r[1], r[2], r[3], r[4], r[5], r[0]) for r in rows]

    def buscar_por_id(self, id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, titulo, duracao_minutos, genero, diretor, elenco FROM filmes WHERE id = ?", (id,))
        r = cursor.fetchone()
        conn.close()
        return Filme(r[1], r[2], r[3], r[4], r[5], r[0]) if r else None
