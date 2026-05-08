class RegistroPublico:
    def __init__(self, sessao_id: int, data: str, publico: int, id: int = None):
        self.id = id
        self.sessao_id = sessao_id
        self.data = data
        self.publico = publico

    def __str__(self):
        return f"[{self.id}] Sessão {self.sessao_id} – {self.data}: {self.publico} espectadores"
