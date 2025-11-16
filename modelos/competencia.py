"""
Módulo que define a classe Competencia para representar competências técnicas e comportamentais.
"""


class Competencia:
    """Classe que representa uma competência profissional."""
    
    def __init__(self, nome: str, tipo: str, descricao: str = ""):
        """
        Inicializa uma competência.
        
        Args:
            nome: Nome da competência (ex: "Lógica", "Criatividade")
            tipo: Tipo da competência ("tecnica" ou "comportamental")
            descricao: Descrição opcional da competência
        """
        self.nome = nome
        self.tipo = tipo
        self.descricao = descricao
    
    def __str__(self):
        return f"{self.nome} ({self.tipo})"
    
    def __repr__(self):
        return f"Competencia(nome='{self.nome}', tipo='{self.tipo}')"

