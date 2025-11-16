"""
Módulo que implementa a interface de linha de comando (CLI) do sistema.
"""

from typing import Optional
import os
from modelos.perfil import Perfil
from sistema.recomendacao import SistemaRecomendacao
from sistema.vagas_api import buscar_vagas_por_carreira


class InterfaceCLI:
    """Classe que gerencia a interface de linha de comando."""
    
    def __init__(self, sistema: SistemaRecomendacao):
        """
        Inicializa a interface CLI.
        
        Args:
            sistema: Instância do SistemaRecomendacao
        """
        self.sistema = sistema
    
    def exibir_menu_principal(self):
        """Exibe o menu principal do sistema."""
        print("\n" + "="*60)
        print("  SISTEMA DE ORIENTAÇÃO DE CARREIRAS - LINKEDÃO")
        print("="*60)
        print("\nMenu Principal:")
        print("1. Cadastrar novo perfil")
        print("2. Analisar perfil existente")
        print("3. Listar perfis cadastrados")
        print("4. Listar carreiras disponíveis")
        print("5. Ver detalhes de uma carreira")
        print("0. Sair")
        print("-"*60)
    
    def cadastrar_perfil(self) -> Optional[Perfil]:
        """
        Interface para cadastrar um novo perfil.
        
        Returns:
            Perfil criado ou None se cancelado
        """
        print("\n" + "="*60)
        print("  CADASTRO DE PERFIL")
        print("="*60)
        
        nome = input("\nNome: ").strip()
        if not nome:
            print("Nome não pode estar vazio!")
            return None
        
        email = input("Email (opcional): ").strip()
        perfil = Perfil(nome, email)
        
        print("\nAgora vamos avaliar suas competências (0-10):")
        print("0 = Iniciante | 5 = Intermediário | 10 = Expert\n")
        
        # Lista competências disponíveis
        competencias = list(self.sistema.competencias_disponiveis.keys())
        
        print("Competências Técnicas:")
        for i, comp in enumerate(competencias[:10], 1):
            print(f"  {i}. {comp}")
        
        print("\nCompetências Comportamentais:")
        for i, comp in enumerate(competencias[10:], 1):
            print(f"  {i+10}. {comp}")
        
        print("\nDigite o número da competência e o nível (ex: 1 7)")
        print("Ou pressione Enter para pular uma competência")
        print("Digite 'fim' para finalizar o cadastro\n")
        
        while True:
            entrada = input("Competência e nível (ou 'fim'): ").strip().lower()
            
            if entrada == 'fim':
                break
            
            try:
                partes = entrada.split()
                if len(partes) == 2:
                    indice = int(partes[0]) - 1
                    nivel = int(partes[1])
                    
                    if 0 <= indice < len(competencias):
                        competencia = competencias[indice]
                        perfil.adicionar_competencia(competencia, nivel)
                        print(f"✓ {competencia}: {nivel}/10")
                    else:
                        print("Número de competência inválido!")
                else:
                    print("Formato inválido! Use: número nível")
            except ValueError:
                print("Entrada inválida! Use números.")
        
        # Adiciona áreas de interesse
        print("\nÁreas de interesse (digite uma por vez, 'fim' para terminar):")
        while True:
            area = input("Área: ").strip()
            if area.lower() == 'fim' or not area:
                break
            perfil.adicionar_area_interesse(area)
        
        self.sistema.cadastrar_perfil(perfil)
        print(f"\n✓ Perfil '{perfil.nome}' cadastrado com sucesso!")
        
        return perfil
    
    def analisar_perfil(self):
        """Interface para analisar um perfil e gerar recomendações."""
        print("\n" + "="*60)
        print("  ANÁLISE DE PERFIL")
        print("="*60)
        
        perfis = self.sistema.listar_perfis()
        
        if not perfis:
            print("\nNenhum perfil cadastrado ainda!")
            return
        
        print("\nPerfis disponíveis:")
        for i, perfil in enumerate(perfis, 1):
            print(f"  {i}. {perfil.nome}")
        
        try:
            escolha = int(input("\nEscolha o número do perfil: ")) - 1
            if 0 <= escolha < len(perfis):
                perfil = perfis[escolha]
                self._exibir_relatorio(perfil)
            else:
                print("Opção inválida!")
        except ValueError:
            print("Entrada inválida!")
    
    def _exibir_relatorio(self, perfil: Perfil):
        """
        Exibe o relatório completo de análise do perfil.
        
        Args:
            perfil: Perfil a ser analisado
        """
        relatorio = self.sistema.gerar_relatorio_completo(perfil)
        
        print("\n" + "="*60)
        print(f"  RELATÓRIO DE ANÁLISE - {perfil.nome.upper()}")
        print("="*60)
        
        # Resumo de competências
        resumo = relatorio['resumo_competencias']
        print("\n📊 RESUMO DE COMPETÊNCIAS:")
        print(f"\n  Fortes ({len(resumo['fortes'])}):")
        for comp in resumo['fortes']:
            print(f"    ✓ {comp}")
        
        print(f"\n  Médias ({len(resumo['medias'])}):")
        for comp in resumo['medias']:
            print(f"    ○ {comp}")
        
        print(f"\n  A Desenvolver ({len(resumo['fracas'])}):")
        for comp in resumo['fracas']:
            print(f"    • {comp}")
        
        # Recomendações
        print("\n" + "="*60)
        print("  🎯 RECOMENDAÇÕES DE CARREIRAS")
        print("="*60)
        
        for idx, rec in enumerate(relatorio['recomendacoes'], 1):
            carreira = rec['carreira']
            compatibilidade = rec['compatibilidade']
            
            print(f"\n{idx}. {carreira.nome}")
            print(f"   Área: {carreira.area}")
            print(f"   Compatibilidade: {compatibilidade:.1f}%")
            print(f"   Descrição: {carreira.descricao}")
            
            # Áreas de aprimoramento
            areas_apr = rec['areas_aprimoramento']
            if areas_apr:
                print(f"\n   📈 Áreas de Aprimoramento:")
                for comp, atual, desejado in areas_apr:
                    print(f"      • {comp}: {atual}/10 → {desejado}/10")
            
            # Trilhas de aprendizado
            trilhas = rec['trilhas_aprendizado']
            if trilhas:
                print(f"\n   📚 Trilhas de Aprendizado:")
                for trilha in trilhas[:5]:  # Limita a 5 trilhas
                    print(f"      → {trilha}")
            
            # Busca vagas para carreiras com mais de 60% de compatibilidade
            if compatibilidade > 60:
                self._exibir_vagas(carreira.nome)
        
        print("\n" + "="*60)
    
    def listar_perfis(self):
        """Lista todos os perfis cadastrados."""
        print("\n" + "="*60)
        print("  PERFIS CADASTRADOS")
        print("="*60)
        
        perfis = self.sistema.listar_perfis()
        
        if not perfis:
            print("\nNenhum perfil cadastrado ainda!")
            return
        
        for i, perfil in enumerate(perfis, 1):
            print(f"\n{i}. {perfil.nome}")
            if perfil.email:
                print(f"   Email: {perfil.email}")
            print(f"   Competências: {len(perfil.competencias)}")
            print(f"   Áreas de interesse: {', '.join(perfil.areas_interesse) if perfil.areas_interesse else 'Nenhuma'}")
    
    def listar_carreiras(self):
        """Lista todas as carreiras disponíveis."""
        print("\n" + "="*60)
        print("  CARREIRAS DISPONÍVEIS")
        print("="*60)
        
        carreiras = self.sistema.listar_carreiras()
        
        if not carreiras:
            print("\nNenhuma carreira cadastrada!")
            return
        
        for i, carreira in enumerate(carreiras, 1):
            print(f"\n{i}. {carreira.nome}")
            print(f"   Área: {carreira.area}")
            print(f"   Descrição: {carreira.descricao}")
            print(f"   Competências necessárias: {len(carreira.competencias_necessarias)}")
    
    def _exibir_vagas(self, nome_carreira: str):
        """
        Busca e exibe vagas do LinkedIn para uma carreira específica.
        
        Args:
            nome_carreira: Nome da carreira para buscar vagas
        """
        # Verifica se a API key está configurada
        api_key = os.getenv('RAPIDAPI_KEY', 'RAPIDAPI_KEY')
        if api_key == 'RAPIDAPI_KEY':
            print(f"\n   💼 Vagas do LinkedIn:")
            print(f"      ⚠️  API do RapidAPI não configurada.")
            print(f"      Configure a variável RAPIDAPI_KEY para ver vagas disponíveis.")
            return
        
        print(f"\n   💼 Buscando vagas do LinkedIn para '{nome_carreira}'...")
        
        try:
            vagas = buscar_vagas_por_carreira(nome_carreira, localizacao="Brazil", limite=5)
            
            if vagas:
                print(f"\n   ✅ {len(vagas)} vaga(s) encontrada(s):")
                print("   " + "-"*58)
                
                for i, vaga in enumerate(vagas, 1):
                    print(f"\n   [{i}] {vaga['titulo']}")
                    print(f"       🏢 Empresa: {vaga['empresa']}")
                    print(f"       📍 Localização: {vaga['localizacao']}")
                    print(f"       ⏰ Tipo: {vaga['tipo_trabalho']} | {vaga['tipo_emprego']}")
                    
                    if vaga.get('seniority') and vaga['seniority'] != 'Não especificado':
                        print(f"       💼 Senioridade: {vaga['seniority']}")
                    
                    if vaga.get('salario') and vaga['salario'] != 'Não informado':
                        print(f"       💰 Salário: {vaga['salario']}")
                    
                    # Descrição resumida
                    if vaga.get('descricao'):
                        descricao = vaga['descricao'][:200] + "..." if len(vaga['descricao']) > 200 else vaga['descricao']
                        print(f"       📄 Descrição: {descricao}")
                    
                    if vaga.get('link') and vaga['link'] != '#':
                        print(f"       🔗 Link: {vaga['link']}")
                    
                    if i < len(vagas):
                        print("   " + "-"*58)
            else:
                print(f"   ℹ️  Nenhuma vaga encontrada no momento.")
                print(f"      Tente novamente mais tarde ou ajuste os filtros de busca.")
                
        except Exception as e:
            print(f"   ⚠️  Erro ao buscar vagas: {str(e)}")
            print(f"      Verifique sua conexão com a internet e a configuração da API.")
    
    def ver_detalhes_carreira(self):
        """Exibe detalhes de uma carreira específica."""
        print("\n" + "="*60)
        print("  DETALHES DA CARREIRA")
        print("="*60)
        
        carreiras = self.sistema.listar_carreiras()
        
        if not carreiras:
            print("\nNenhuma carreira cadastrada!")
            return
        
        print("\nCarreiras disponíveis:")
        for i, carreira in enumerate(carreiras, 1):
            print(f"  {i}. {carreira.nome}")
        
        try:
            escolha = int(input("\nEscolha o número da carreira: ")) - 1
            if 0 <= escolha < len(carreiras):
                carreira = carreiras[escolha]
                
                print("\n" + "="*60)
                print(f"  {carreira.nome.upper()}")
                print("="*60)
                print(f"\nÁrea: {carreira.area}")
                print(f"Descrição: {carreira.descricao}")
                
                print("\n📋 Competências Necessárias:")
                for comp, peso in sorted(carreira.competencias_necessarias.items(), 
                                       key=lambda x: x[1], reverse=True):
                    nivel_texto = "Essencial" if peso >= 8 else "Importante" if peso >= 5 else "Desejável"
                    print(f"  • {comp}: {peso}/10 ({nivel_texto})")
                
                print("\n📚 Trilhas de Aprendizado:")
                for trilha in carreira.trilhas_aprendizado:
                    print(f"  → {trilha}")
                
            else:
                print("Opção inválida!")
        except ValueError:
            print("Entrada inválida!")
    
    def executar(self):
        """Executa o loop principal da interface."""
        while True:
            self.exibir_menu_principal()
            
            try:
                opcao = input("\nEscolha uma opção: ").strip()
                
                if opcao == '0':
                    print("\nObrigado por usar o Linkedão! Até logo! 👋")
                    break
                elif opcao == '1':
                    self.cadastrar_perfil()
                elif opcao == '2':
                    self.analisar_perfil()
                elif opcao == '3':
                    self.listar_perfis()
                elif opcao == '4':
                    self.listar_carreiras()
                elif opcao == '5':
                    self.ver_detalhes_carreira()
                else:
                    print("\nOpção inválida! Tente novamente.")
                
                input("\nPressione Enter para continuar...")
                
            except KeyboardInterrupt:
                print("\n\nOperação cancelada pelo usuário.")
                break
            except Exception as e:
                print(f"\nErro: {e}")
                input("Pressione Enter para continuar...")

