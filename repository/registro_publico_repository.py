from db.database import get_connection
from model.registro_publico import RegistroPublico


class RegistroPublicoRepository:

    def salvar(self, registro: RegistroPublico):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO registros_publico (sessao_id, data, publico) VALUES (?, ?, ?)",
            (registro.sessao_id, registro.data, registro.publico)
        )
        conn.commit()
        registro.id = cursor.lastrowid
        conn.close()
        return registro

    def total_por_sessao(self, sessao_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT COALESCE(SUM(publico), 0) FROM registros_publico WHERE sessao_id = ?",
            (sessao_id,)
        )
        total = cursor.fetchone()[0]
        conn.close()
        return total

    def total_por_filme(self, filme_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT COALESCE(SUM(rp.publico), 0)
               FROM registros_publico rp
               JOIN sessoes s ON rp.sessao_id = s.id
               WHERE s.filme_id = ?''',
            (filme_id,)
        )
        total = cursor.fetchone()[0]
        conn.close()
        return total

    def total_por_cinema(self, cinema_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT COALESCE(SUM(rp.publico), 0)
               FROM registros_publico rp
               JOIN sessoes s ON rp.sessao_id = s.id
               WHERE s.cinema_id = ?''',
            (cinema_id,)
        )
        total = cursor.fetchone()[0]
        conn.close()
        return total
