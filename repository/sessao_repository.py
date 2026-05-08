from datetime import datetime, timedelta
from db.database import get_connection
from model.sessao import Sessao

INTERVALO_MINIMO_MINUTOS = 15


class SessaoRepository:

    def salvar(self, sessao: Sessao):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO sessoes (cinema_id, filme_id, data_hora, sala) VALUES (?, ?, ?, ?)",
            (sessao.cinema_id, sessao.filme_id, sessao.data_hora, sessao.sala)
        )
        conn.commit()
        sessao.id = cursor.lastrowid
        conn.close()
        return sessao

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, cinema_id, filme_id, data_hora, sala FROM sessoes")
        rows = cursor.fetchall()
        conn.close()
        return [Sessao(r[1], r[2], r[3], r[4], r[0]) for r in rows]

    def buscar_por_id(self, id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, cinema_id, filme_id, data_hora, sala FROM sessoes WHERE id = ?", (id,))
        r = cursor.fetchone()
        conn.close()
        return Sessao(r[1], r[2], r[3], r[4], r[0]) if r else None

    def listar_por_cinema(self, cinema_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, cinema_id, filme_id, data_hora, sala FROM sessoes WHERE cinema_id = ?", (cinema_id,))
        rows = cursor.fetchall()
        conn.close()
        return [Sessao(r[1], r[2], r[3], r[4], r[0]) for r in rows]

    def existe_conflito(self, cinema_id: int, sala: str, data_hora_nova: str, duracao_nova_min: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT s.data_hora, f.duracao_minutos
               FROM sessoes s JOIN filmes f ON s.filme_id = f.id
               WHERE s.cinema_id = ? AND s.sala = ?''',
            (cinema_id, sala)
        )
        rows = cursor.fetchall()
        conn.close()

        inicio_nova = datetime.fromisoformat(data_hora_nova)
        fim_nova = inicio_nova + timedelta(minutes=duracao_nova_min + INTERVALO_MINIMO_MINUTOS)

        for r in rows:
            inicio = datetime.fromisoformat(r[0])
            fim = inicio + timedelta(minutes=r[1] + INTERVALO_MINIMO_MINUTOS)
            if inicio_nova < fim and fim_nova > inicio:
                return True
        return False
