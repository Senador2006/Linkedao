"""
Módulo que define a classe Carreira para representar carreiras profissionais.
"""

from typing import Dict, List


class Carreira:
    """Classe que representa uma carreira profissional."""
    
    def __init__(self, nome: str, area: str, descricao: str = ""):
        """
        Inicializa uma carreira.
        
        Args:
            nome: Nome da carreira (ex: "Desenvolvedor Full Stack")
            area: Área da carreira (ex: "Tecnologia", "Design")
            descricao: Descrição da carreira
        """
        self.nome = nome
        self.area = area
        self.descricao = descricao
        # Dicionário que mapeia competências necessárias e seus pesos (0-10)
        self.competencias_necessarias: Dict[str, int] = {}
        # Lista de trilhas de aprendizado recomendadas
        self.trilhas_aprendizado: List[str] = []
    
    def adicionar_competencia(self, nome_competencia: str, peso: int):
        """
        Adiciona uma competência necessária para esta carreira.
        
        Args:
            nome_competencia: Nome da competência
            peso: Peso/importância da competência (0-10)
        """
        if peso < 0:
            peso = 0
        elif peso > 10:
            peso = 10
        self.competencias_necessarias[nome_competencia] = peso
    
    def adicionar_trilha(self, trilha: str):
        """
        Adiciona uma trilha de aprendizado.
        
        Args:
            trilha: Nome da trilha de aprendizado
        """
        if trilha not in self.trilhas_aprendizado:
            self.trilhas_aprendizado.append(trilha)
    
    def calcular_compatibilidade(self, competencias_perfil: Dict[str, int]) -> float:
        """
        Calcula a compatibilidade do perfil com esta carreira.
        
        Args:
            competencias_perfil: Dicionário com competências e níveis do perfil
            
        Returns:
            Score de compatibilidade (0-100)
        """
        if not self.competencias_necessarias:
            return 0.0
        
        total_peso = sum(self.competencias_necessarias.values())
        if total_peso == 0:
            return 0.0
        
        score = 0.0
        for competencia, peso_necessario in self.competencias_necessarias.items():
            nivel_perfil = competencias_perfil.get(competencia, 0)
            # Calcula o score ponderado: (nível do perfil / 10) * peso da competência
            contribuicao = (nivel_perfil / 10.0) * peso_necessario
            score += contribuicao
        
        # Normaliza para 0-100
        compatibilidade = (score / total_peso) * 100
        return round(compatibilidade, 2)
    
    def __str__(self):
        return f"{self.nome} - {self.area}"
    
    def __repr__(self):
        return f"Carreira(nome='{self.nome}', area='{self.area}')"

