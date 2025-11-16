"""
Módulo que implementa o sistema de recomendação de carreiras.
"""

from typing import List, Dict, Tuple
from modelos.perfil import Perfil
from modelos.carreira import Carreira


class SistemaRecomendacao:
    """Classe que gerencia o sistema de recomendação de carreiras."""
    
    def __init__(self):
        """Inicializa o sistema de recomendação."""
        # Lista de carreiras cadastradas
        self.carreiras: List[Carreira] = []
        # Lista de perfis cadastrados
        self.perfis: List[Perfil] = []
        # Dicionário de competências disponíveis
        self.competencias_disponiveis: Dict[str, str] = {}
    
    def cadastrar_carreira(self, carreira: Carreira):
        """
        Cadastra uma nova carreira no sistema.
        
        Args:
            carreira: Objeto Carreira a ser cadastrado
        """
        if carreira not in self.carreiras:
            self.carreiras.append(carreira)
    
    def cadastrar_perfil(self, perfil: Perfil):
        """
        Cadastra um novo perfil no sistema.
        
        Args:
            perfil: Objeto Perfil a ser cadastrado
        """
        if perfil not in self.perfis:
            self.perfis.append(perfil)
    
    def registrar_competencia(self, nome: str, tipo: str):
        """
        Registra uma competência disponível no sistema.
        
        Args:
            nome: Nome da competência
            tipo: Tipo da competência ("tecnica" ou "comportamental")
        """
        self.competencias_disponiveis[nome] = tipo
    
    def gerar_recomendacoes(self, perfil: Perfil, top_n: int = 5) -> List[Tuple[Carreira, float]]:
        """
        Gera recomendações de carreiras para um perfil.
        
        Args:
            perfil: Perfil a ser analisado
            top_n: Número de recomendações a retornar
            
        Returns:
            Lista de tuplas (Carreira, score_compatibilidade) ordenada por score
        """
        recomendacoes = []
        
        for carreira in self.carreiras:
            compatibilidade = carreira.calcular_compatibilidade(perfil.competencias)
            recomendacoes.append((carreira, compatibilidade))
        
        # Ordena por compatibilidade (maior primeiro)
        recomendacoes.sort(key=lambda x: x[1], reverse=True)
        
        return recomendacoes[:top_n]
    
    def gerar_trilhas_aprendizado(self, perfil: Perfil, carreira: Carreira) -> List[str]:
        """
        Gera trilhas de aprendizado baseadas nas lacunas do perfil.
        
        Args:
            perfil: Perfil a ser analisado
            carreira: Carreira alvo
            
        Returns:
            Lista de trilhas de aprendizado recomendadas
        """
        # Retorna as trilhas da carreira
        trilhas = carreira.trilhas_aprendizado.copy()
        
        # Adiciona trilhas baseadas nas competências fracas
        competencias_fracas = perfil.obter_competencias_fracas(
            carreira.competencias_necessarias
        )
        
        for competencia, nivel_atual, nivel_desejado in competencias_fracas:
            trilha = f"Desenvolver {competencia} (nível atual: {nivel_atual}/10, objetivo: {nivel_desejado}/10)"
            if trilha not in trilhas:
                trilhas.append(trilha)
        
        return trilhas
    
    def gerar_relatorio_completo(self, perfil: Perfil) -> Dict:
        """
        Gera um relatório completo de análise do perfil.
        
        Args:
            perfil: Perfil a ser analisado
            
        Returns:
            Dicionário com informações do relatório
        """
        recomendacoes = self.gerar_recomendacoes(perfil, top_n=5)
        
        relatorio = {
            'perfil': perfil,
            'recomendacoes': [],
            'resumo_competencias': self._resumir_competencias(perfil)
        }
        
        for carreira, score in recomendacoes:
            trilhas = self.gerar_trilhas_aprendizado(perfil, carreira)
            areas_aprimoramento = perfil.obter_competencias_fracas(
                carreira.competencias_necessarias, limite=3
            )
            
            relatorio['recomendacoes'].append({
                'carreira': carreira,
                'compatibilidade': score,
                'trilhas_aprendizado': trilhas,
                'areas_aprimoramento': areas_aprimoramento
            })
        
        return relatorio
    
    def _resumir_competencias(self, perfil: Perfil) -> Dict[str, List[str]]:
        """
        Resume as competências do perfil por tipo.
        
        Args:
            perfil: Perfil a ser analisado
            
        Returns:
            Dicionário com competências agrupadas por tipo
        """
        resumo = {
            'fortes': [],
            'medias': [],
            'fracas': []
        }
        
        for competencia, nivel in perfil.competencias.items():
            if nivel >= 7:
                resumo['fortes'].append(f"{competencia} ({nivel}/10)")
            elif nivel >= 4:
                resumo['medias'].append(f"{competencia} ({nivel}/10)")
            else:
                resumo['fracas'].append(f"{competencia} ({nivel}/10)")
        
        return resumo
    
    def buscar_perfil_por_nome(self, nome: str) -> Perfil:
        """
        Busca um perfil pelo nome.
        
        Args:
            nome: Nome do perfil a buscar
            
        Returns:
            Perfil encontrado ou None
        """
        for perfil in self.perfis:
            if perfil.nome.lower() == nome.lower():
                return perfil
        return None
    
    def listar_carreiras(self) -> List[Carreira]:
        """
        Retorna lista de todas as carreiras cadastradas.
        
        Returns:
            Lista de carreiras
        """
        return self.carreiras.copy()
    
    def listar_perfis(self) -> List[Perfil]:
        """
        Retorna lista de todos os perfis cadastrados.
        
        Returns:
            Lista de perfis
        """
        return self.perfis.copy()

