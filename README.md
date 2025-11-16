# Linkedão - Sistema de Orientação de Carreiras

<div align="center">

![Linkedão](https://img.shields.io/badge/Linkedão-Orientação%20de%20Carreiras-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=for-the-badge&logo=flask)

**Sistema inteligente de orientação de carreiras com integração ao LinkedIn**

[Funcionalidades](#-funcionalidades) • [Instalação](#-instalação) • [Uso](#-como-usar) • [Tecnologias](#-tecnologias-utilizadas)

</div>

---

## 📋 Descrição do Projeto

O **Linkedão** é um sistema inteligente de orientação de carreiras desenvolvido em Python orientado a objetos. O sistema analisa perfis profissionais baseando-se em competências técnicas e comportamentais, gerando recomendações personalizadas de carreiras, trilhas de aprendizado e áreas de aprimoramento.

### 🎯 O Que o Sistema Faz

O Linkedão funciona como um **consultor de carreira digital** que:

1. **Avalia seu perfil profissional**: Analisa suas competências técnicas e comportamentais através de uma avaliação interativa
2. **Calcula compatibilidade**: Compara seu perfil com diferentes carreiras usando um algoritmo de scoring inteligente
3. **Recomenda carreiras**: Identifica as 5 carreiras mais compatíveis com seu perfil atual
4. **Sugere desenvolvimento**: Indica quais competências você precisa desenvolver e em que nível
5. **Busca oportunidades**: Conecta você com vagas reais do LinkedIn relacionadas às carreiras recomendadas
6. **Fornece trilhas de aprendizado**: Apresenta caminhos personalizados para seu desenvolvimento profissional

### ✨ Diferenciais

- 🎯 **Análise Inteligente**: Algoritmo de recomendação baseado em compatibilidade de competências com scoring preciso (0-100%)
- 💼 **Integração com LinkedIn**: Busca automática de vagas reais através da API do RapidAPI, exibindo apenas oportunidades relevantes
- 📊 **Visualizações Interativas**: Interface web moderna com gráficos, métricas visuais e badges informativos
- 🎓 **Trilhas de Aprendizado**: Sugestões personalizadas de desenvolvimento profissional baseadas nas lacunas identificadas
- 🔍 **Análise Detalhada**: Identificação precisa de competências fortes, intermediárias e áreas de desenvolvimento
- 🌐 **Duas Interfaces**: Disponível tanto via web (navegador) quanto via linha de comando (CLI)
- 📱 **Design Responsivo**: Interface adaptável a diferentes dispositivos (desktop, tablet, mobile)

### 🎓 Contexto Educacional

O projeto conecta lógica de programação e automação ao desenvolvimento humano e profissional, preparando pessoas para o trabalho do futuro através de análises inteligentes de perfis e recomendações estratégicas. É uma ferramenta educacional que demonstra:

- Conceitos de Programação Orientada a Objetos
- Algoritmos de recomendação e matching
- Integração com APIs externas
- Desenvolvimento de interfaces (Web e CLI)
- Arquitetura de software modular e escalável

---

## 🎯 Propósito

### Objetivo Principal

O Linkedão foi desenvolvido para **facilitar a orientação profissional** e ajudar pessoas a:

- ✅ **Descobrir seu potencial**: Analisar competências técnicas e comportamentais de forma objetiva
- ✅ **Identificar oportunidades**: Encontrar carreiras compatíveis com o perfil do usuário
- ✅ **Planejar desenvolvimento**: Receber trilhas de aprendizado personalizadas e áreas de aprimoramento específicas
- ✅ **Conectar com o mercado**: Acessar vagas reais do LinkedIn baseadas nas carreiras recomendadas
- ✅ **Tomar decisões informadas**: Facilitar a tomada de decisão sobre desenvolvimento de carreira com dados concretos

### Público-Alvo

- 🎓 **Estudantes**: Que estão escolhendo ou mudando de área de estudo
- 💼 **Profissionais em transição**: Que buscam mudar de carreira ou área
- 🚀 **Desenvolvedores**: Que querem entender melhor seu perfil técnico
- 📈 **Gestores de RH**: Que precisam avaliar perfis e competências
- 🎯 **Orientadores profissionais**: Que buscam ferramentas de apoio para orientação

### Problema que Resolve

Muitas pessoas têm dificuldade em:
- Identificar quais carreiras são compatíveis com seu perfil atual
- Saber quais competências precisam desenvolver para alcançar seus objetivos
- Encontrar oportunidades de trabalho alinhadas com suas habilidades
- Planejar um caminho de desenvolvimento profissional estruturado

O Linkedão resolve esses problemas através de uma análise automatizada e inteligente, fornecendo recomendações baseadas em dados e conectando o usuário com oportunidades reais do mercado.

---

## 🚀 Instalação e Configuração

### Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- **Python 3.7 ou superior** ([Download Python](https://www.python.org/downloads/))
- **pip** (gerenciador de pacotes Python - geralmente vem com Python)
- **Git** (opcional, para clonar o repositório)
- **Conta no RapidAPI** (opcional, para busca de vagas do LinkedIn)

### Verificação do Ambiente

Verifique se o Python está instalado corretamente:

```bash
python --version
# ou
python3 --version
```

Deve retornar algo como: `Python 3.7.x` ou superior.

### Instalação Passo a Passo

#### 1. Clone ou Baixe o Repositório

**Opção A: Via Git (Recomendado)**
```bash
git clone <url-do-repositorio>
cd Linkedao
```

**Opção B: Download Manual**
- Baixe o arquivo ZIP do repositório
- Extraia em uma pasta de sua preferência
- Navegue até a pasta no terminal

#### 2. Crie um Ambiente Virtual (Recomendado)

Criar um ambiente virtual isola as dependências do projeto:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

**Como saber se está ativado?** Você verá `(venv)` no início da linha do terminal.

#### 3. Instale as Dependências

Com o ambiente virtual ativado, instale todas as dependências:

```bash
pip install -r requirements.txt
```

**Dependências instaladas:**
- Flask 3.0.0 (Framework web)
- Flask-CORS 4.0.0 (Suporte CORS)
- Requests 2.32.5 (Requisições HTTP)
- python-dotenv 1.2.1 (Variáveis de ambiente)

#### 4. Configure a API do RapidAPI (Opcional)

Para habilitar a busca de vagas do LinkedIn:

**Passo 1:** Crie uma conta gratuita em [RapidAPI](https://rapidapi.com/)

**Passo 2:** Assine a API "LinkedIn Job Search API"
- Acesse: https://rapidapi.com/hub
- Procure por "LinkedIn Job Search API"
- Escolha um plano (pode haver plano gratuito com limites)

**Passo 3:** Obtenha sua chave da API
- Vá para "My Apps" no RapidAPI
- Copie sua chave (X-RapidAPI-Key)

**Passo 4:** Configure a variável de ambiente

**Windows (PowerShell):**
```powershell
$env:RAPIDAPI_KEY="sua_chave_aqui"
```

**Windows (CMD):**
```cmd
set RAPIDAPI_KEY=sua_chave_aqui
```

**Linux/Mac:**
```bash
export RAPIDAPI_KEY="sua_chave_aqui"
```

**Para tornar permanente (Linux/Mac):**
```bash
echo 'export RAPIDAPI_KEY="sua_chave_aqui"' >> ~/.bashrc
source ~/.bashrc
```

**Nota**: Se a chave não estiver configurada, o sistema continuará funcionando normalmente, mas não exibirá vagas do LinkedIn. Você verá uma mensagem informativa quando tentar analisar um perfil.

### Verificação da Instalação

Teste se tudo está funcionando:

```bash
# Verifique se o Python encontra os módulos
python -c "import flask; print('Flask instalado:', flask.__version__)"
```

Se não houver erros, a instalação foi bem-sucedida!

---

## 💻 Instruções de Execução

### Opção 1: Interface Web (Recomendado) 🌐

#### Iniciando o Servidor

1. **Certifique-se de estar no diretório do projeto:**
   ```bash
   cd Linkedao
   ```

2. **Ative o ambiente virtual** (se ainda não estiver ativo):
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Execute o servidor Flask:**
   ```bash
   python app.py
   ```

4. **Acesse no navegador:**
   ```
   http://localhost:5000
   ```

#### Funcionalidades da Interface Web:

- ✅ **Cadastro de Perfis**: Interface intuitiva com sliders para avaliação de competências (0-10)
- ✅ **Análise Visual**: Gráficos e métricas visuais de compatibilidade com cores e badges
- ✅ **Busca de Vagas**: Exibição automática de vagas do LinkedIn para carreiras com >60% de compatibilidade
- ✅ **Navegação por Abas**: Interface organizada em seções (Cadastro, Análise, Carreiras, Perfis)
- ✅ **Design Responsivo**: Funciona perfeitamente em desktop, tablet e mobile
- ✅ **Feedback Visual**: Toast notifications e loading states para melhor UX

#### Fluxo de Uso na Interface Web:

1. **Cadastrar Perfil** → Preencha nome, email, avalie competências, adicione áreas de interesse
2. **Analisar Perfil** → Selecione um perfil cadastrado e visualize recomendações
3. **Explorar Carreiras** → Veja todas as carreiras disponíveis e seus detalhes
4. **Ver Perfis** → Liste todos os perfis cadastrados no sistema

### Opção 2: Interface CLI (Linha de Comando) 💻

#### Iniciando a CLI

1. **Certifique-se de estar no diretório do projeto:**
   ```bash
   cd Linkedao
   ```

2. **Ative o ambiente virtual** (se ainda não estiver ativo):
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Execute o arquivo principal:**
   ```bash
   python main.py
   ```

#### Menu Interativo

O sistema exibirá um menu com as seguintes opções:

```
============================================================
  SISTEMA DE ORIENTAÇÃO DE CARREIRAS - LINKEDÃO
============================================================

Menu Principal:
1. Cadastrar novo perfil
2. Analisar perfil existente
3. Listar perfis cadastrados
4. Listar carreiras disponíveis
5. Ver detalhes de uma carreira
0. Sair
------------------------------------------------------------
```

#### Fluxo de Uso na CLI:

1. **Cadastrar Perfil (Opção 1)**:
   - Informe nome e email
   - Avalie competências digitando número e nível (ex: "1 7")
   - Adicione áreas de interesse
   - Digite 'fim' para finalizar

2. **Analisar Perfil (Opção 2)**:
   - Selecione um perfil da lista
   - Visualize resumo de competências
   - Veja recomendações de carreiras
   - **Para carreiras com >60%**: Vagas do LinkedIn são exibidas automaticamente

3. **Listar Perfis (Opção 3)**:
   - Veja todos os perfis cadastrados
   - Informações resumidas de cada perfil

4. **Listar Carreiras (Opção 4)**:
   - Veja todas as carreiras disponíveis
   - Descrições e áreas de cada carreira

5. **Ver Detalhes (Opção 5)**:
   - Selecione uma carreira específica
   - Veja competências necessárias e trilhas de aprendizado

#### Exemplo de Uso na CLI:

```bash
$ python main.py

Escolha uma opção: 1

Nome: João Silva
Email: joao@email.com

Agora vamos avaliar suas competências (0-10):
0 = Iniciante | 5 = Intermediário | 10 = Expert

Competência e nível (ou 'fim'): 1 8
✓ Lógica de Programação: 8/10

Competência e nível (ou 'fim'): 2 7
✓ Python: 7/10

Competência e nível (ou 'fim'): fim

✓ Perfil 'João Silva' cadastrado com sucesso!
```

### Encerrando o Sistema

**Interface Web:**
- Pressione `Ctrl + C` no terminal onde o servidor está rodando

**Interface CLI:**
- Digite `0` no menu principal ou pressione `Ctrl + C`

---

## 🏗️ Arquitetura do Sistema

### Estrutura de Arquivos

```
Linkedao/
│
├── app.py                           # Servidor Flask (API REST + Frontend)
│                                     # - Rotas da API REST
│                                     # - Servidor de arquivos estáticos
│                                     # - Integração com busca de vagas
│
├── main.py                          # Arquivo principal CLI
│                                     # - Inicializa o sistema
│                                     # - Carrega dados iniciais
│                                     # - Executa interface CLI
│
├── modelos/                         # Módulo de modelos de dados (POO)
│   ├── __init__.py                  # Inicialização do módulo
│   ├── perfil.py                    # Classe Perfil
│   ├── competencia.py               # Classe Competencia
│   └── carreira.py                  # Classe Carreira
│
├── sistema/                         # Módulo do sistema de recomendação
│   ├── __init__.py                  # Inicialização do módulo
│   ├── recomendacao.py              # Classe SistemaRecomendacao
│   ├── dados_iniciais.py            # Dados padrão (carreiras e competências)
│   └── vagas_api.py                 # Integração com API do RapidAPI
│                                     # - Funções de busca de vagas
│                                     # - Formatação de dados
│
├── interface/                       # Módulo de interfaces CLI
│   ├── __init__.py                  # Inicialização do módulo
│   └── cli.py                       # Classe InterfaceCLI
│                                     # - Menu interativo
│                                     # - Entrada e validação de dados
│                                     # - Exibição de resultados
│
├── templates/                        # Templates HTML (Jinja2)
│   └── index.html                   # Interface web principal
│                                     # - Estrutura HTML
│                                     # - Formulários e navegação
│
├── static/                          # Arquivos estáticos
│   ├── css/
│   │   └── style.css                # Estilos da interface web
│   │                                 # - Design responsivo
│   │                                 # - Animações e transições
│   │                                 # - Estilos para vagas
│   └── js/
│       └── app.js                    # JavaScript da aplicação
│                                     # - Comunicação com API REST
│                                     # - Renderização dinâmica
│                                     # - Gerenciamento de estado
│
├── requirements.txt                  # Dependências do projeto
├── README.md                        # Documentação do projeto
└── .gitignore                       # Arquivos ignorados pelo Git
```

### Estrutura de Classes

#### Classe `Perfil` (`modelos/perfil.py`)

Representa um perfil profissional com suas competências e áreas de interesse.

**Atributos:**
- `nome` (str): Nome da pessoa
- `email` (str): Email (opcional)
- `competencias` (dict): Dicionário mapeando competências e níveis (0-10)
  - Exemplo: `{"Python": 8, "Lógica de Programação": 7}`
- `areas_interesse` (list): Lista de áreas de interesse
  - Exemplo: `["Tecnologia", "Desenvolvimento"]`
- `data_criacao` (datetime): Data de criação do perfil

**Métodos principais:**
- `adicionar_competencia(nome: str, nivel: int)`: Adiciona/atualiza uma competência
- `obter_competencias_fracas(carreira_competencias: dict, limite: int)`: Identifica competências que precisam desenvolvimento
- `adicionar_area_interesse(area: str)`: Adiciona área de interesse
- `obter_competencias_fortes()`: Retorna competências com nível >= 7
- `obter_competencias_medias()`: Retorna competências com nível entre 4-6

**Exemplo de uso:**
```python
perfil = Perfil("João Silva", "joao@email.com")
perfil.adicionar_competencia("Python", 8)
perfil.adicionar_competencia("SQL", 6)
perfil.adicionar_area_interesse("Data Science")
```

#### Classe `Competencia` (`modelos/competencia.py`)

Representa uma competência técnica ou comportamental.

**Atributos:**
- `nome` (str): Nome da competência
- `tipo` (str): Tipo ("tecnica" ou "comportamental")
- `descricao` (str): Descrição opcional da competência

**Métodos principais:**
- Métodos de acesso aos atributos

#### Classe `Carreira` (`modelos/carreira.py`)

Representa uma carreira profissional com suas competências necessárias.

**Atributos:**
- `nome` (str): Nome da carreira
- `area` (str): Área da carreira (ex: "Tecnologia", "Design")
- `descricao` (str): Descrição detalhada da carreira
- `competencias_necessarias` (dict): Dicionário com competências e pesos (0-10)
  - Exemplo: `{"Python": 9, "SQL": 8, "Machine Learning": 7}`
- `trilhas_aprendizado` (list): Lista de trilhas de aprendizado recomendadas

**Métodos principais:**
- `adicionar_competencia(nome: str, peso: int)`: Adiciona competência necessária com peso
- `calcular_compatibilidade(competencias_perfil: dict) -> float`: Calcula compatibilidade com um perfil (0-100%)
- `adicionar_trilha(trilha: str)`: Adiciona trilha de aprendizado

**Exemplo de uso:**
```python
carreira = Carreira("Cientista de Dados", "Tecnologia", "Analisa dados...")
carreira.adicionar_competencia("Python", 9)
carreira.adicionar_competencia("SQL", 8)
compatibilidade = carreira.calcular_compatibilidade(perfil.competencias)
```

#### Classe `SistemaRecomendacao` (`sistema/recomendacao.py`)

Gerencia o sistema completo de recomendação e coordena todas as operações.

**Atributos:**
- `carreiras` (list): Lista de objetos Carreira cadastradas
- `perfis` (list): Lista de objetos Perfil cadastrados
- `competencias_disponiveis` (dict): Dicionário de competências disponíveis
  - Formato: `{"Nome Competência": "tipo"}`

**Métodos principais:**
- `cadastrar_carreira(carreira: Carreira)`: Cadastra nova carreira no sistema
- `cadastrar_perfil(perfil: Perfil)`: Cadastra novo perfil no sistema
- `registrar_competencia(nome: str, tipo: str)`: Registra uma competência disponível
- `gerar_recomendacoes(perfil: Perfil, top_n: int) -> List[Tuple]`: Gera recomendações de carreiras
  - Retorna lista de tuplas (Carreira, score_compatibilidade)
- `gerar_trilhas_aprendizado(perfil: Perfil, carreira: Carreira) -> List[str]`: Gera trilhas personalizadas
- `gerar_relatorio_completo(perfil: Perfil) -> dict`: Gera relatório completo de análise
  - Retorna dicionário com resumo de competências e recomendações
- `buscar_perfil_por_nome(nome: str) -> Perfil`: Busca perfil pelo nome
- `listar_carreiras() -> List[Carreira]`: Retorna lista de carreiras
- `listar_perfis() -> List[Perfil]`: Retorna lista de perfis

**Exemplo de uso:**
```python
sistema = SistemaRecomendacao()
sistema.cadastrar_perfil(perfil)
recomendacoes = sistema.gerar_recomendacoes(perfil, top_n=5)
relatorio = sistema.gerar_relatorio_completo(perfil)
```

#### Classe `InterfaceCLI` (`interface/cli.py`)

Gerencia a interface de linha de comando e interação com o usuário.

**Atributos:**
- `sistema` (SistemaRecomendacao): Instância do sistema de recomendação

**Métodos principais:**
- `executar()`: Executa o loop principal da interface
- `exibir_menu_principal()`: Exibe o menu principal
- `cadastrar_perfil() -> Optional[Perfil]`: Interface para cadastro de perfil
- `analisar_perfil()`: Interface para análise e recomendações
- `listar_perfis()`: Lista perfis cadastrados
- `listar_carreiras()`: Lista carreiras disponíveis
- `ver_detalhes_carreira()`: Exibe detalhes de uma carreira específica
- `_exibir_relatorio(perfil: Perfil)`: Exibe relatório completo (método privado)
- `_exibir_vagas(nome_carreira: str)`: Busca e exibe vagas do LinkedIn (método privado)

### Relacionamento entre Classes

```
SistemaRecomendacao
    ├── gerencia → List[Perfil]
    ├── gerencia → List[Carreira]
    └── usa → vagas_api.py (busca de vagas)

Perfil
    └── contém → dict[competências]
    └── contém → list[áreas_interesse]

Carreira
    └── contém → dict[competencias_necessarias]
    └── calcula → compatibilidade com Perfil

InterfaceCLI
    └── usa → SistemaRecomendacao
    └── exibe → resultados formatados
```

### Fluxo de Dados

```
Usuário → InterfaceCLI → SistemaRecomendacao → Carreira/Perfil
                                              ↓
                                         vagas_api.py → RapidAPI
                                              ↓
                                         Formatação → Exibição
```

---

## 💡 Funcionalidades

### 1. Cadastro de Perfil 👤

- Cadastro de informações pessoais (nome, email)
- Avaliação de competências técnicas e comportamentais (escala 0-10)
- Definição de áreas de interesse
- Interface intuitiva com sliders interativos

### 2. Análise de Perfil 📊

- Análise automática das competências do perfil
- Cálculo de compatibilidade com diferentes carreiras
- Identificação de competências fortes, intermediárias e fracas
- Geração de recomendações personalizadas

### 3. Recomendações Inteligentes 🎯

- **Top 5 carreiras** mais compatíveis com o perfil
- **Score de compatibilidade** (0-100%)
- **Áreas de aprimoramento** identificadas com níveis atuais e desejados
- **Trilhas de aprendizado** sugeridas personalizadas

### 4. Busca de Vagas do LinkedIn 💼

- **Busca automática** de vagas reais do LinkedIn através da API do RapidAPI
- Vagas exibidas apenas para carreiras com **>60% de compatibilidade**
- Informações detalhadas de cada vaga:
  - Título e empresa
  - Localização completa
  - Tipo de trabalho (Remoto/Presencial/Híbrido)
  - Tipo de emprego (Tempo Integral/Meio Período/Estágio)
  - Salário (quando disponível)
  - Nível de senioridade
  - Descrição da vaga
  - Link direto para candidatura

### 5. Exploração de Carreiras 🔍

- Listagem de todas as carreiras disponíveis
- Detalhes de cada carreira
- Competências necessárias e seus pesos
- Trilhas de aprendizado recomendadas

---

## 🔧 Tecnologias Utilizadas

### Backend

| Tecnologia | Versão | Descrição |
|------------|--------|-----------|
| **Python** | 3.7+ | Linguagem de programação principal |
| **Flask** | 3.0.0 | Framework web para API REST |
| **Flask-CORS** | 4.0.0 | Suporte a CORS para requisições do frontend |
| **Requests** | 2.32.5 | Biblioteca para requisições HTTP à API do RapidAPI |
| **python-dotenv** | 1.2.1 | Gerenciamento de variáveis de ambiente |

### Frontend

| Tecnologia | Descrição |
|------------|-----------|
| **HTML5** | Estrutura semântica da interface |
| **CSS3** | Estilização moderna com gradientes, animações e design responsivo |
| **JavaScript (Vanilla)** | Lógica da interface e comunicação com API REST |
| **Design Responsivo** | Interface adaptável a diferentes tamanhos de tela |

### APIs Externas

| Serviço | Descrição |
|---------|-----------|
| **RapidAPI - LinkedIn Job Search API** | API para busca de vagas do LinkedIn em tempo real |

### Paradigmas e Conceitos

- ✅ **Programação Orientada a Objetos**: Classes, herança, encapsulamento
- ✅ **Estruturas de Dados**: Listas, tuplas, dicionários
- ✅ **REST API**: Arquitetura de API RESTful
- ✅ **Algoritmos de Recomendação**: Sistema de scoring e compatibilidade

---

## 🔄 Como o Sistema Funciona

### Fluxo de Funcionamento

```
1. CADASTRO DE PERFIL
   ↓
   Usuário informa nome, email e avalia competências (0-10)
   ↓
2. ANÁLISE DE COMPETÊNCIAS
   ↓
   Sistema identifica competências fortes, intermediárias e fracas
   ↓
3. CÁLCULO DE COMPATIBILIDADE
   ↓
   Para cada carreira:
   - Compara competências do perfil com competências necessárias
   - Calcula score de compatibilidade (0-100%)
   ↓
4. GERAÇÃO DE RECOMENDAÇÕES
   ↓
   - Ordena carreiras por compatibilidade
   - Identifica áreas de aprimoramento
   - Gera trilhas de aprendizado personalizadas
   ↓
5. BUSCA DE VAGAS (se compatibilidade > 60%)
   ↓
   - Conecta com API do RapidAPI
   - Busca vagas do LinkedIn relacionadas à carreira
   - Formata e exibe informações detalhadas
   ↓
6. APRESENTAÇÃO DOS RESULTADOS
   ↓
   - Exibe recomendações com gráficos visuais
   - Mostra vagas disponíveis com badges e informações completas
   - Fornece links diretos para candidatura
```

### Algoritmo de Recomendação

O sistema calcula a compatibilidade entre um perfil e uma carreira usando:

1. **Para cada competência necessária da carreira:**
   - Obtém o nível do perfil (0-10)
   - Multiplica pelo peso da competência na carreira
   - Soma todas as contribuições

2. **Normalização:**
   - Normaliza o resultado para uma escala de 0-100%

3. **Ordenação:**
   - Ordena as carreiras por compatibilidade decrescente
   - Retorna as top N carreiras mais compatíveis

### Processamento de Vagas

Quando uma carreira tem compatibilidade > 60%:

1. **Busca na API:**
   - Envia requisição para RapidAPI com título da carreira
   - Recebe lista de vagas do LinkedIn

2. **Formatação de Dados:**
   - Extrai informações relevantes (empresa, localização, salário, etc.)
   - Formata tipo de trabalho (Remoto/Presencial/Híbrido)
   - Traduz tipos de emprego para português
   - Formata salário quando disponível

3. **Exibição:**
   - Organiza informações em cards visuais
   - Adiciona badges coloridos para tipo de trabalho
   - Fornece link direto para candidatura

---

## 📊 Estruturas de Dados Utilizadas

O sistema utiliza extensivamente:

- **Dicionários**: Para mapear competências e níveis, competências necessárias e pesos
- **Listas**: Para armazenar carreiras, perfis, trilhas de aprendizado, áreas de interesse, vagas
- **Tuplas**: Para retornar pares ordenados (carreira, score) e triplas (competência, atual, desejado)

---

## 🎓 Carreiras Disponíveis

O sistema vem pré-configurado com 8 carreiras:

1. **Desenvolvedor Full Stack** - Tecnologia
2. **Cientista de Dados** - Tecnologia
3. **Desenvolvedor Mobile** - Tecnologia
4. **Especialista em Cloud Computing** - Tecnologia
5. **Designer UX/UI** - Design
6. **Especialista em Segurança Cibernética** - Tecnologia
7. **Product Manager** - Gestão
8. **Arquiteto de Software** - Tecnologia

Cada carreira possui:
- Competências necessárias com pesos específicos
- Trilhas de aprendizado recomendadas
- Descrição detalhada da área

---

## 🎬 Demonstração

### Demonstração Completa - Interface Web

#### Passo 1: Iniciar o Sistema

```bash
$ python app.py

============================================================
  SERVIDOR LINKEDÃO INICIANDO
============================================================

✓ Sistema inicializado com 8 carreiras
✓ 20 competências disponíveis

🌐 Servidor rodando em: http://localhost:5000
============================================================
```

#### Passo 2: Cadastrar um Perfil

1. Acesse `http://localhost:5000` no navegador
2. Na aba **"Cadastrar Perfil"**:
   - **Nome**: "Maria Silva"
   - **Email**: "maria@email.com"
   - **Competências**: Use os sliders para avaliar
     - Python: 8/10
     - SQL: 7/10
     - Machine Learning: 6/10
     - Lógica de Programação: 9/10
   - **Áreas de Interesse**: "Tecnologia, Data Science"
3. Clique em **"Cadastrar Perfil"**
4. Veja a mensagem de sucesso: ✅ "Perfil Maria Silva cadastrado com sucesso!"

#### Passo 3: Analisar o Perfil

1. Vá para a aba **"Analisar Perfil"**
2. Selecione "Maria Silva" no dropdown
3. Clique em **"Analisar Perfil"**
4. Aguarde o processamento (loading)

#### Passo 4: Visualizar Resultados

**Resumo de Competências:**
```
✅ Competências Fortes (2)
   ✓ Lógica de Programação (9/10)
   ✓ Python (8/10)

⚠️ Competências Intermediárias (1)
   ○ SQL (7/10)

📈 Áreas de Desenvolvimento (1)
   • Machine Learning (6/10)
```

**Recomendações de Carreiras:**

```
1. Cientista de Dados
   Compatibilidade: 85.5%
   Área: Tecnologia
   
   📈 Áreas de Aprimoramento:
      • Machine Learning: 6/10 → 8/10
   
   📚 Trilhas de Aprendizado:
      → Curso de Machine Learning com Python
      → Estatística Aplicada
   
   💼 Vagas Disponíveis no LinkedIn:
   ┌─────────────────────────────────────────┐
   │ [1] Data Scientist                      │
   │     🏢 Empresa: TechCorp                 │
   │     📍 Localização: São Paulo, SP        │
   │     ⏰ Tipo: Remoto | Tempo Integral    │
   │     💰 Salário: R$ 8.000 - R$ 12.000   │
   │     🔗 Link: [Ver vaga no LinkedIn]    │
   └─────────────────────────────────────────┘
```

### Demonstração Completa - Interface CLI

#### Exemplo de Sessão Completa

```bash
$ python main.py

============================================================
  INICIANDO SISTEMA DE ORIENTAÇÃO DE CARREIRAS
============================================================

Carregando dados iniciais...
✓ Sistema inicializado com 8 carreiras
✓ 20 competências disponíveis

============================================================
  SISTEMA DE ORIENTAÇÃO DE CARREIRAS - LINKEDÃO
============================================================

Menu Principal:
1. Cadastrar novo perfil
2. Analisar perfil existente
3. Listar perfis cadastrados
4. Listar carreiras disponíveis
5. Ver detalhes de uma carreira
0. Sair
------------------------------------------------------------

Escolha uma opção: 1

============================================================
  CADASTRO DE PERFIL
============================================================

Nome: João Santos
Email: joao@email.com

Agora vamos avaliar suas competências (0-10):
0 = Iniciante | 5 = Intermediário | 10 = Expert

Competências Técnicas:
  1. Lógica de Programação
  2. Python
  3. JavaScript
  ...

Digite o número da competência e o nível (ex: 1 7)
Ou pressione Enter para pular uma competência
Digite 'fim' para finalizar o cadastro

Competência e nível (ou 'fim'): 1 9
✓ Lógica de Programação: 9/10

Competência e nível (ou 'fim'): 2 8
✓ Python: 8/10

Competência e nível (ou 'fim'): 3 7
✓ JavaScript: 7/10

Competência e nível (ou 'fim'): fim

Áreas de interesse (digite uma por vez, 'fim' para terminar):
Área: Desenvolvimento Web
Área: Frontend
Área: fim

✓ Perfil 'João Santos' cadastrado com sucesso!

Pressione Enter para continuar...

Escolha uma opção: 2

============================================================
  ANÁLISE DE PERFIL
============================================================

Perfis disponíveis:
  1. João Santos

Escolha o número do perfil: 1

============================================================
  RELATÓRIO DE ANÁLISE - JOÃO SANTOS
============================================================

📊 RESUMO DE COMPETÊNCIAS:

  Fortes (2):
    ✓ Lógica de Programação (9/10)
    ✓ Python (8/10)

  Médias (1):
    ○ JavaScript (7/10)

  A Desenvolver (0):

============================================================
  🎯 RECOMENDAÇÕES DE CARREIRAS
============================================================

1. Desenvolvedor Full Stack
   Área: Tecnologia
   Compatibilidade: 82.3%
   Descrição: Desenvolve aplicações web completas...

   📈 Áreas de Aprimoramento:
      • React: 0/10 → 8/10
      • Node.js: 0/10 → 7/10

   📚 Trilhas de Aprendizado:
      → Curso completo de React
      → Node.js do zero ao avançado
      → Desenvolvimento Full Stack

   💼 Buscando vagas do LinkedIn para 'Desenvolvedor Full Stack'...

   ✅ 3 vaga(s) encontrada(s):
   --------------------------------------------------------

   [1] Desenvolvedor Full Stack
       🏢 Empresa: StartupTech
       📍 Localização: São Paulo, SP
       ⏰ Tipo: Remoto | Tempo Integral
       💼 Senioridade: Pleno
       💰 Salário: R$ 6.000 - R$ 9.000
       📄 Descrição: Buscamos desenvolvedor full stack...
       🔗 Link: https://linkedin.com/jobs/view/...

   --------------------------------------------------------

2. Arquiteto de Software
   Área: Tecnologia
   Compatibilidade: 75.8%
   ...
```

### Exemplo de Saída com Vagas

Quando uma carreira tem compatibilidade > 60% e a API está configurada:

```
💼 Buscando vagas do LinkedIn para 'Cientista de Dados'...

✅ 5 vaga(s) encontrada(s):
--------------------------------------------------------

[1] Data Scientist - Machine Learning
    🏢 Empresa: DataCorp Solutions
    📍 Localização: Rio de Janeiro, RJ
    ⏰ Tipo: Híbrido | Tempo Integral
    💼 Senioridade: Pleno
    💰 Salário: USD 5.000 - USD 7.000/year
    📄 Descrição: Estamos procurando um Data Scientist...
    🔗 Link: https://www.linkedin.com/jobs/view/...

--------------------------------------------------------

[2] Cientista de Dados - Python
    🏢 Empresa: TechAnalytics
    📍 Localização: São Paulo, SP
    ⏰ Tipo: Remoto | Tempo Integral
    💼 Senioridade: Sênior
    💰 Salário: R$ 12.000 - R$ 15.000
    📄 Descrição: Oportunidade para cientista de dados...
    🔗 Link: https://www.linkedin.com/jobs/view/...
```

### Casos de Uso Demonstrados

1. **Estudante buscando orientação**: Cadastra perfil com competências básicas, recebe recomendações e trilhas de aprendizado
2. **Profissional em transição**: Analisa perfil atual, identifica carreiras compatíveis e vê vagas disponíveis
3. **Desenvolvedor explorando opções**: Compara diferentes carreiras e vê requisitos específicos de cada uma
4. **Gestor de RH**: Usa o sistema para entender perfis e competências necessárias para diferentes carreiras

---

## 🔍 API Endpoints

O sistema expõe os seguintes endpoints REST:

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/api/carreiras` | Lista todas as carreiras disponíveis |
| `GET` | `/api/competencias` | Lista todas as competências disponíveis |
| `GET` | `/api/perfis` | Lista todos os perfis cadastrados |
| `POST` | `/api/perfil` | Cadastra um novo perfil |
| `GET` | `/api/analisar/<nome_perfil>` | Analisa um perfil e retorna recomendações + vagas |
| `GET` | `/api/carreira/<nome_carreira>` | Retorna detalhes de uma carreira específica |

---

## 📈 Melhorias Futuras

- [ ] Persistência de dados (banco de dados ou arquivos JSON)
- [ ] Sistema de autenticação de usuários
- [ ] Histórico de análises e evolução do perfil
- [ ] Exportação de relatórios em PDF
- [ ] Integração com outras APIs de vagas
- [ ] Sistema de favoritos para vagas
- [ ] Notificações de novas vagas
- [ ] Dashboard com estatísticas e métricas
- [ ] Sistema de recomendações baseado em machine learning

---

## 🐛 Troubleshooting

### Problema: Vagas não aparecem

**Solução**: Verifique se a variável de ambiente `RAPIDAPI_KEY` está configurada corretamente. O sistema continuará funcionando sem a chave, mas não exibirá vagas.

### Problema: Erro ao iniciar o servidor

**Solução**: Certifique-se de que todas as dependências estão instaladas:
```bash
pip install -r requirements.txt
```

### Problema: Porta 5000 já está em uso

**Solução**: Altere a porta no arquivo `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use outra porta
```

---

## 👥 Contribuições

Este é um projeto acadêmico desenvolvido para demonstrar conceitos de:

- ✅ Programação Orientada a Objetos
- ✅ Estruturas de dados em Python
- ✅ Algoritmos de recomendação
- ✅ Interface de usuário (CLI e Web)
- ✅ Integração com APIs externas
- ✅ Arquitetura REST API

---

## 📄 Licença

Este projeto é desenvolvido para fins educacionais.

---

## 🙏 Agradecimentos

- **RapidAPI** pela API de busca de vagas do LinkedIn
- **Flask** pela excelente framework web
- Comunidade Python pela vasta documentação e recursos

---

<div align="center">

**Desenvolvido com ❤️ para preparar profissionais para o futuro do trabalho**

[⬆ Voltar ao topo](#linkedão---sistema-de-orientação-de-carreiras)

</div>
