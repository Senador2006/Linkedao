"""
Módulo que define a classe Perfil para representar perfis profissionais.
"""

from typing import Dict, List
from datetime import datetime


class Perfil:
    """Classe que representa um perfil profissional."""
    
    def __init__(self, nome: str, email: str = ""):
        """
        Inicializa um perfil profissional.
        
        Args:
            nome: Nome da pessoa
            email: Email opcional
        """
        self.nome = nome
        self.email = email
        # Dicionário que mapeia competências e seus níveis (0-10)
        self.competencias: Dict[str, int] = {}
        # Lista de áreas de interesse
        self.areas_interesse: List[str] = []
        # Data de criação do perfil
        self.data_criacao = datetime.now()
    
    def adicionar_competencia(self, nome_competencia: str, nivel: int):
        """
        Adiciona ou atualiza uma competência ao perfil.
        
        Args:
            nome_competencia: Nome da competência
            nivel: Nível da competência (0-10)
        """
        if nivel < 0:
            nivel = 0
        elif nivel > 10:
            nivel = 10
        self.competencias[nome_competencia] = nivel
    
    def adicionar_area_interesse(self, area: str):
        """
        Adiciona uma área de interesse.
        
        Args:
            area: Nome da área de interesse
        """
        if area not in self.areas_interesse:
            self.areas_interesse.append(area)
    
    def obter_nivel_competencia(self, nome_competencia: str) -> int:
        """
        Obtém o nível de uma competência específica.
        
        Args:
            nome_competencia: Nome da competência
            
        Returns:
            Nível da competência (0-10) ou 0 se não existir
        """
        return self.competencias.get(nome_competencia, 0)
    
    def obter_competencias_fracas(self, competencias_necessarias: Dict[str, int], 
                                   limite: int = 5) -> List[tuple]:
        """
        Identifica competências que precisam ser desenvolvidas.
        
        Args:
            competencias_necessarias: Dicionário com competências necessárias e pesos
            limite: Número máximo de competências a retornar
            
        Returns:
            Lista de tuplas (competencia, nivel_atual, nivel_desejado)
        """
        gaps = []
        for competencia, peso_necessario in competencias_necessarias.items():
            nivel_atual = self.competencias.get(competencia, 0)
            # Considera que o nível desejado é proporcional ao peso necessário
            nivel_desejado = peso_necessario
            if nivel_atual < nivel_desejado:
                gaps.append((competencia, nivel_atual, nivel_desejado))
        
        # Ordena por maior gap (diferença entre desejado e atual)
        gaps.sort(key=lambda x: x[2] - x[1], reverse=True)
        return gaps[:limite]
    
    def __str__(self):
        return f"Perfil: {self.nome}"
    
    def __repr__(self):
        return f"Perfil(nome='{self.nome}', email='{self.email}')"

