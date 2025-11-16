"""
Módulo que inicializa dados padrão do sistema (carreiras e competências).
"""

from modelos.carreira import Carreira
from sistema.recomendacao import SistemaRecomendacao


def inicializar_dados(sistema: SistemaRecomendacao):
    """
    Inicializa o sistema com dados padrão de carreiras e competências.
    
    Args:
        sistema: Instância do SistemaRecomendacao
    """
    # Registra competências disponíveis
    competencias_tecnicas = [
        ("Lógica de Programação", "tecnica"),
        ("Python", "tecnica"),
        ("JavaScript", "tecnica"),
        ("Banco de Dados", "tecnica"),
        ("Cloud Computing", "tecnica"),
        ("Machine Learning", "tecnica"),
        ("DevOps", "tecnica"),
        ("UI/UX Design", "tecnica"),
        ("Mobile Development", "tecnica"),
        ("Cybersecurity", "tecnica")
    ]
    
    competencias_comportamentais = [
        ("Criatividade", "comportamental"),
        ("Colaboração", "comportamental"),
        ("Adaptabilidade", "comportamental"),
        ("Comunicação", "comportamental"),
        ("Liderança", "comportamental"),
        ("Resolução de Problemas", "comportamental"),
        ("Pensamento Crítico", "comportamental"),
        ("Gestão de Tempo", "comportamental"),
        ("Trabalho em Equipe", "comportamental"),
        ("Proatividade", "comportamental")
    ]
    
    for nome, tipo in competencias_tecnicas + competencias_comportamentais:
        sistema.registrar_competencia(nome, tipo)
    
    # Cria carreiras e suas competências necessárias
    carreiras_dados = [
        {
            "nome": "Desenvolvedor Full Stack",
            "area": "Tecnologia",
            "descricao": "Desenvolve aplicações web completas, tanto frontend quanto backend",
            "competencias": {
                "Lógica de Programação": 10,
                "Python": 8,
                "JavaScript": 9,
                "Banco de Dados": 8,
                "Criatividade": 6,
                "Colaboração": 7,
                "Resolução de Problemas": 9
            },
            "trilhas": [
                "Fundamentos de Programação Web",
                "Frameworks Frontend (React, Vue)",
                "APIs RESTful e GraphQL",
                "Versionamento com Git"
            ]
        },
        {
            "nome": "Cientista de Dados",
            "area": "Tecnologia",
            "descricao": "Analisa grandes volumes de dados para extrair insights valiosos",
            "competencias": {
                "Lógica de Programação": 10,
                "Python": 10,
                "Machine Learning": 9,
                "Banco de Dados": 9,
                "Pensamento Crítico": 9,
                "Resolução de Problemas": 9,
                "Comunicação": 7
            },
            "trilhas": [
                "Estatística e Análise de Dados",
                "Machine Learning e Deep Learning",
                "Visualização de Dados",
                "Big Data e Cloud Computing"
            ]
        },
        {
            "nome": "Desenvolvedor Mobile",
            "area": "Tecnologia",
            "descricao": "Cria aplicativos para dispositivos móveis (iOS e Android)",
            "competencias": {
                "Lógica de Programação": 9,
                "Mobile Development": 10,
                "UI/UX Design": 8,
                "Criatividade": 8,
                "Adaptabilidade": 7,
                "Trabalho em Equipe": 7
            },
            "trilhas": [
                "Desenvolvimento iOS (Swift)",
                "Desenvolvimento Android (Kotlin)",
                "React Native ou Flutter",
                "Design de Interfaces Mobile"
            ]
        },
        {
            "nome": "Especialista em Cloud Computing",
            "area": "Tecnologia",
            "descricao": "Gerencia e otimiza infraestruturas em nuvem",
            "competencias": {
                "Cloud Computing": 10,
                "DevOps": 9,
                "Banco de Dados": 8,
                "Lógica de Programação": 7,
                "Adaptabilidade": 8,
                "Resolução de Problemas": 9,
                "Proatividade": 8
            },
            "trilhas": [
                "AWS, Azure ou Google Cloud",
                "Containerização (Docker, Kubernetes)",
                "Infraestrutura como Código",
                "Monitoramento e Segurança em Cloud"
            ]
        },
        {
            "nome": "Designer UX/UI",
            "area": "Design",
            "descricao": "Cria experiências de usuário intuitivas e visualmente atraentes",
            "competencias": {
                "UI/UX Design": 10,
                "Criatividade": 10,
                "Comunicação": 9,
                "Colaboração": 8,
                "Pensamento Crítico": 8,
                "Adaptabilidade": 7
            },
            "trilhas": [
                "Design Thinking",
                "Ferramentas de Design (Figma, Adobe XD)",
                "Pesquisa de Usuários",
                "Prototipagem e Testes"
            ]
        },
        {
            "nome": "Especialista em Segurança Cibernética",
            "area": "Tecnologia",
            "descricao": "Protege sistemas e dados contra ameaças digitais",
            "competencias": {
                "Cybersecurity": 10,
                "Lógica de Programação": 8,
                "Pensamento Crítico": 9,
                "Resolução de Problemas": 10,
                "Adaptabilidade": 8,
                "Gestão de Tempo": 7
            },
            "trilhas": [
                "Ethical Hacking",
                "Análise de Vulnerabilidades",
                "Compliance e Regulamentações",
                "Forensics Digital"
            ]
        },
        {
            "nome": "Product Manager",
            "area": "Gestão",
            "descricao": "Gerencia o desenvolvimento e evolução de produtos digitais",
            "competencias": {
                "Liderança": 9,
                "Comunicação": 10,
                "Colaboração": 9,
                "Pensamento Crítico": 9,
                "Resolução de Problemas": 8,
                "Gestão de Tempo": 8,
                "Proatividade": 9
            },
            "trilhas": [
                "Gestão de Produtos Digitais",
                "Metodologias Ágeis (Scrum, Kanban)",
                "Análise de Métricas e KPIs",
                "Stakeholder Management"
            ]
        },
        {
            "nome": "Arquiteto de Software",
            "area": "Tecnologia",
            "descricao": "Projeta arquiteturas robustas e escaláveis para sistemas",
            "competencias": {
                "Lógica de Programação": 10,
                "Python": 8,
                "Cloud Computing": 9,
                "DevOps": 8,
                "Pensamento Crítico": 10,
                "Liderança": 8,
                "Comunicação": 8
            },
            "trilhas": [
                "Padrões de Arquitetura",
                "Microserviços e Sistemas Distribuídos",
                "Performance e Escalabilidade",
                "Documentação Técnica"
            ]
        }
    ]
    
    # Cria e cadastra as carreiras
    for dados in carreiras_dados:
        carreira = Carreira(
            nome=dados["nome"],
            area=dados["area"],
            descricao=dados["descricao"]
        )
        
        # Adiciona competências necessárias
        for competencia, peso in dados["competencias"].items():
            carreira.adicionar_competencia(competencia, peso)
        
        # Adiciona trilhas de aprendizado
        for trilha in dados["trilhas"]:
            carreira.adicionar_trilha(trilha)
        
        sistema.cadastrar_carreira(carreira)

