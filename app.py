"""
Servidor Flask para o sistema de orientação de carreiras Linkedão.
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from sistema.recomendacao import SistemaRecomendacao
from sistema.dados_iniciais import inicializar_dados
from sistema.vagas_api import buscar_vagas_por_carreira
from modelos.perfil import Perfil
import json

app = Flask(__name__)
CORS(app)  # Permite requisições do frontend

# Inicializa o sistema
sistema = SistemaRecomendacao()
inicializar_dados(sistema)

# Armazena perfis em memória (em produção, usar banco de dados)
perfis_cache = {}


@app.route('/')
def index():
    """Rota principal que serve o frontend."""
    return render_template('index.html')


@app.route('/api/carreiras', methods=['GET'])
def listar_carreiras():
    """Retorna lista de todas as carreiras."""
    carreiras = []
    for carreira in sistema.listar_carreiras():
        carreiras.append({
            'nome': carreira.nome,
            'area': carreira.area,
            'descricao': carreira.descricao,
            'competencias_necessarias': carreira.competencias_necessarias,
            'trilhas_aprendizado': carreira.trilhas_aprendizado
        })
    return jsonify({'carreiras': carreiras})


@app.route('/api/competencias', methods=['GET'])
def listar_competencias():
    """Retorna lista de competências disponíveis."""
    competencias = []
    for nome, tipo in sistema.competencias_disponiveis.items():
        competencias.append({
            'nome': nome,
            'tipo': tipo
        })
    return jsonify({'competencias': competencias})


@app.route('/api/perfis', methods=['GET'])
def listar_perfis():
    """Retorna lista de perfis cadastrados."""
    perfis = []
    for perfil in sistema.listar_perfis():
        perfis.append({
            'nome': perfil.nome,
            'email': perfil.email,
            'competencias': perfil.competencias,
            'areas_interesse': perfil.areas_interesse
        })
    return jsonify({'perfis': perfis})


@app.route('/api/perfil', methods=['POST'])
def cadastrar_perfil():
    """Cadastra um novo perfil."""
    try:
        data = request.json
        nome = data.get('nome', '').strip()
        email = data.get('email', '').strip()
        competencias = data.get('competencias', {})
        areas_interesse = data.get('areas_interesse', [])
        
        if not nome:
            return jsonify({'erro': 'Nome é obrigatório'}), 400
        
        perfil = Perfil(nome, email)
        
        # Adiciona competências
        for competencia, nivel in competencias.items():
            perfil.adicionar_competencia(competencia, int(nivel))
        
        # Adiciona áreas de interesse
        for area in areas_interesse:
            if area.strip():
                perfil.adicionar_area_interesse(area.strip())
        
        sistema.cadastrar_perfil(perfil)
        
        return jsonify({
            'sucesso': True,
            'mensagem': f'Perfil {nome} cadastrado com sucesso!',
            'perfil': {
                'nome': perfil.nome,
                'email': perfil.email,
                'competencias': perfil.competencias,
                'areas_interesse': perfil.areas_interesse
            }
        }), 201
        
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@app.route('/api/analisar/<nome_perfil>', methods=['GET'])
def analisar_perfil(nome_perfil):
    """Analisa um perfil e retorna recomendações."""
    try:
        perfil = sistema.buscar_perfil_por_nome(nome_perfil)
        
        if not perfil:
            return jsonify({'erro': 'Perfil não encontrado'}), 404
        
        relatorio = sistema.gerar_relatorio_completo(perfil)
        
        # Formata o relatório para JSON
        resultado = {
            'perfil': {
                'nome': perfil.nome,
                'email': perfil.email,
                'competencias': perfil.competencias,
                'areas_interesse': perfil.areas_interesse
            },
            'resumo_competencias': relatorio['resumo_competencias'],
            'recomendacoes': []
        }
        
        for rec in relatorio['recomendacoes']:
            carreira = rec['carreira']
            compatibilidade = rec['compatibilidade']
            areas_apr = []
            for comp, atual, desejado in rec['areas_aprimoramento']:
                areas_apr.append({
                    'competencia': comp,
                    'nivel_atual': atual,
                    'nivel_desejado': desejado
                })
            
            # Busca vagas apenas para carreiras com mais de 60% de compatibilidade
            vagas = []
            if compatibilidade > 60:
                try:
                    vagas = buscar_vagas_por_carreira(carreira.nome, localizacao="Brazil", limite=5)
                except Exception as e:
                    print(f"Erro ao buscar vagas para {carreira.nome}: {str(e)}")
                    vagas = []
            
            resultado['recomendacoes'].append({
                'carreira': {
                    'nome': carreira.nome,
                    'area': carreira.area,
                    'descricao': carreira.descricao
                },
                'compatibilidade': compatibilidade,
                'trilhas_aprendizado': rec['trilhas_aprendizado'],
                'areas_aprimoramento': areas_apr,
                'vagas': vagas
            })
        
        return jsonify(resultado), 200
        
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@app.route('/api/carreira/<nome_carreira>', methods=['GET'])
def detalhes_carreira(nome_carreira):
    """Retorna detalhes de uma carreira específica."""
    try:
        carreiras = sistema.listar_carreiras()
        carreira_encontrada = None
        
        for carreira in carreiras:
            if carreira.nome.lower() == nome_carreira.lower():
                carreira_encontrada = carreira
                break
        
        if not carreira_encontrada:
            return jsonify({'erro': 'Carreira não encontrada'}), 404
        
        return jsonify({
            'nome': carreira_encontrada.nome,
            'area': carreira_encontrada.area,
            'descricao': carreira_encontrada.descricao,
            'competencias_necessarias': carreira_encontrada.competencias_necessarias,
            'trilhas_aprendizado': carreira_encontrada.trilhas_aprendizado
        }), 200
        
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


if __name__ == '__main__':
    print("\n" + "="*60)
    print("  SERVIDOR LINKEDÃO INICIANDO")
    print("="*60)
    print(f"\n✓ Sistema inicializado com {len(sistema.carreiras)} carreiras")
    print(f"✓ {len(sistema.competencias_disponiveis)} competências disponíveis")
    print("\n🌐 Servidor rodando em: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

