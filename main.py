"""
Arquivo principal do sistema de orientação de carreiras Linkedão.
"""

from sistema.recomendacao import SistemaRecomendacao
from sistema.dados_iniciais import inicializar_dados
from interface.cli import InterfaceCLI


def main():
    """Função principal que inicializa e executa o sistema."""
    print("\n" + "="*60)
    print("  INICIANDO SISTEMA DE ORIENTAÇÃO DE CARREIRAS")
    print("="*60)
    print("\nCarregando dados iniciais...")
    
    # Cria e inicializa o sistema
    sistema = SistemaRecomendacao()
    inicializar_dados(sistema)
    
    print(f"✓ Sistema inicializado com {len(sistema.carreiras)} carreiras")
    print(f"✓ {len(sistema.competencias_disponiveis)} competências disponíveis")
    
    # Cria e executa a interface
    interface = InterfaceCLI(sistema)
    interface.executar()


if __name__ == "__main__":
    main()

