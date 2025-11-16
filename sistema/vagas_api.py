"""
Módulo para buscar vagas de trabalho usando a API do RapidAPI (LinkedIn Job Search).
"""

import requests
import os
from typing import List, Dict, Optional


def _formatar_tipo_emprego(employment_types: List[str]) -> str:
    """
    Formata os tipos de emprego para português.
    
    Args:
        employment_types: Lista de tipos de emprego (ex: ["FULL_TIME", "PART_TIME"])
        
    Returns:
        String formatada com os tipos de emprego
    """
    if not employment_types:
        return "Não especificado"
    
    mapeamento = {
        "FULL_TIME": "Tempo Integral",
        "PART_TIME": "Meio Período",
        "CONTRACTOR": "Contratado",
        "TEMPORARY": "Temporário",
        "INTERN": "Estágio",
        "VOLUNTEER": "Voluntário",
        "OTHER": "Outro"
    }
    
    tipos_formatados = [mapeamento.get(tipo, tipo) for tipo in employment_types]
    return ", ".join(tipos_formatados)


def _formatar_localizacao(vaga: Dict) -> str:
    """
    Extrai e formata a localização da vaga.
    
    Args:
        vaga: Dicionário com dados da vaga
        
    Returns:
        String com a localização formatada
    """
    # Prioriza locations_derived que já vem formatado
    if vaga.get('locations_derived') and len(vaga['locations_derived']) > 0:
        return ", ".join(vaga['locations_derived'])
    
    # Se não tiver, tenta locations_raw
    if vaga.get('locations_raw') and len(vaga['locations_raw']) > 0:
        loc = vaga['locations_raw'][0]
        if isinstance(loc, dict) and 'address' in loc:
            addr = loc['address']
            partes = []
            if addr.get('addressLocality'):
                partes.append(addr['addressLocality'])
            if addr.get('addressRegion'):
                partes.append(addr['addressRegion'])
            if addr.get('addressCountry'):
                partes.append(addr['addressCountry'])
            if partes:
                return ", ".join(partes)
    
    return "Localização não informada"


def _formatar_tipo_trabalho(vaga: Dict) -> str:
    """
    Determina o tipo de trabalho (Remoto, Presencial, Híbrido).
    
    Args:
        vaga: Dicionário com dados da vaga
        
    Returns:
        String com o tipo de trabalho
    """
    remote_derived = vaga.get('remote_derived', False)
    location_type = vaga.get('location_type')
    
    if remote_derived or location_type == "TELECOMMUTE":
        return "Remoto"
    elif location_type == "HYBRID":
        return "Híbrido"
    else:
        return "Presencial"


def _formatar_salario(salary_raw: Optional[Dict]) -> str:
    """
    Formata informações de salário.
    
    Args:
        salary_raw: Dicionário com dados de salário
        
    Returns:
        String formatada com o salário ou "Não informado"
    """
    if not salary_raw:
        return "Não informado"
    
    try:
        currency = salary_raw.get('currency', '')
        value = salary_raw.get('value', {})
        
        if isinstance(value, dict):
            min_value = value.get('minValue')
            max_value = value.get('maxValue')
            unit = value.get('unitText', 'YEAR')
            
            if min_value and max_value:
                if min_value == max_value:
                    return f"{currency} {min_value:,.0f}/{unit.lower()}"
                else:
                    return f"{currency} {min_value:,.0f} - {max_value:,.0f}/{unit.lower()}"
            elif min_value:
                return f"{currency} {min_value:,.0f}+/{unit.lower()}"
            elif max_value:
                return f"Até {currency} {max_value:,.0f}/{unit.lower()}"
    except Exception:
        pass
    
    return "Não informado"


def _formatar_vaga(vaga: Dict) -> Dict:
    """
    Formata uma vaga individual extraindo todos os campos relevantes.
    
    Args:
        vaga: Dicionário com dados brutos da vaga da API
        
    Returns:
        Dicionário formatado com os dados da vaga
    """
    return {
        'titulo': vaga.get('title', 'Título não disponível'),
        'empresa': vaga.get('organization', 'Empresa não informada'),
        'localizacao': _formatar_localizacao(vaga),
        'tipo_trabalho': _formatar_tipo_trabalho(vaga),
        'tipo_emprego': _formatar_tipo_emprego(vaga.get('employment_type', [])),
        'salario': _formatar_salario(vaga.get('salary_raw')),
        'seniority': vaga.get('seniority', 'Não especificado'),
        'descricao': vaga.get('description_text', vaga.get('description', 'Descrição não disponível')),
        'link': vaga.get('url', '#'),
        'data_postada': vaga.get('date_posted', ''),
        'organizacao_logo': vaga.get('organization_logo', ''),
        'organizacao_url': vaga.get('organization_url', '')
    }


def buscar_vagas_linkedin(titulo: str, localizacao: str = "Brazil", limite: int = 10) -> List[Dict]:
    """
    Busca vagas de trabalho no LinkedIn usando a API do RapidAPI.
    
    Args:
        titulo: Título da vaga ou área de trabalho (ex: "Data Engineer")
        localizacao: Localização para buscar vagas (padrão: "Brazil")
        limite: Número máximo de vagas a retornar (padrão: 10)
        
    Returns:
        Lista de dicionários com informações das vagas encontradas
    """
    url = "https://linkedin-job-search-api.p.rapidapi.com/active-jb-24h"
    
    # Obtém a chave da API do ambiente ou usa uma variável padrão
    # IMPORTANTE: Configure a variável de ambiente RAPIDAPI_KEY ou defina aqui
    api_key = os.getenv('RAPIDAPI_KEY', 'RAPIDAPI_KEY')
    
    # Se a chave não estiver configurada, retorna lista vazia
    if api_key == 'RAPIDAPI_KEY':
        print("⚠️  AVISO: RAPIDAPI_KEY não configurada. Configure a variável de ambiente ou edite o código.")
        return []
    
    querystring = {
        "limit": str(limite),
        "offset": "0",
        "title_filter": f'"{titulo}"',
        "location_filter": f'"{localizacao}"',
        "description_type": "text"
    }
    
    headers = {
        "x-rapidapi-key": api_key,
        "x-rapidapi-host": "linkedin-job-search-api.p.rapidapi.com"
    }
    
    try:
        response = requests.get(url, headers=headers, params=querystring, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            # Formata os dados das vagas
            vagas = []
            if isinstance(data, dict) and 'data' in data:
                vagas_data = data['data']
            elif isinstance(data, list):
                vagas_data = data
            else:
                vagas_data = []
            
            for vaga in vagas_data[:limite]:
                vaga_formatada = _formatar_vaga(vaga)
                vagas.append(vaga_formatada)
            
            return vagas
        else:
            print(f"⚠️  Erro ao buscar vagas: Status {response.status_code}")
            return []
            
    except requests.exceptions.RequestException as e:
        print(f"⚠️  Erro ao conectar com a API: {str(e)}")
        return []
    except Exception as e:
        print(f"⚠️  Erro inesperado ao buscar vagas: {str(e)}")
        return []


def buscar_vagas_por_carreira(nome_carreira: str, localizacao: str = "Brazil", limite: int = 5) -> List[Dict]:
    """
    Busca vagas relacionadas a uma carreira específica.
    
    Args:
        nome_carreira: Nome da carreira (ex: "Data Engineer", "Software Engineer")
        localizacao: Localização para buscar vagas
        limite: Número máximo de vagas a retornar
        
    Returns:
        Lista de vagas encontradas
    """
    return buscar_vagas_linkedin(nome_carreira, localizacao, limite)

