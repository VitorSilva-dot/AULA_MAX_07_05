class Sessao:
    def __init__(self, cinema_id: int, filme_id: int, data_hora: str, sala: str, id: int = None):
        self.id = id
        self.cinema_id = cinema_id
        self.filme_id = filme_id
        self.data_hora = data_hora
        self.sala = sala

    def __str__(self):
        return f"[{self.id}] Sala {self.sala} – {self.data_hora} (Cinema {self.cinema_id} | Filme {self.filme_id})"
