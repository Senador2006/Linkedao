// API Base URL
const API_BASE = '';

// Estado da aplicação
let competencias = [];
let carreiras = [];
let perfis = [];

// Inicialização
document.addEventListener('DOMContentLoaded', () => {
    initTabs();
    loadCompetencias();
    loadCarreiras();
    loadPerfis();
    setupFormCadastro();
    setupAnalise();
});

// Sistema de Tabs
function initTabs() {
    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetTab = btn.getAttribute('data-tab');
            
            // Remove active de todos
            tabButtons.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            // Adiciona active ao selecionado
            btn.classList.add('active');
            document.getElementById(targetTab).classList.add('active');
        });
    });
}

// Carregar Competências
async function loadCompetencias() {
    try {
        const response = await fetch(`${API_BASE}/api/competencias`);
        const data = await response.json();
        competencias = data.competencias;
        renderCompetencias();
    } catch (error) {
        showToast('Erro ao carregar competências', 'error');
        console.error(error);
    }
}

function renderCompetencias() {
    const grid = document.getElementById('competenciasGrid');
    grid.innerHTML = '';

    competencias.forEach(comp => {
        const item = document.createElement('div');
        item.className = 'competencia-item';
        
        const tipoClass = comp.tipo === 'tecnica' ? 'tecnica' : 'comportamental';
        
        item.innerHTML = `
            <label>
                ${comp.nome}
                <span class="tipo-badge ${tipoClass}">${comp.tipo}</span>
            </label>
            <input 
                type="range" 
                min="0" 
                max="10" 
                value="0" 
                data-competencia="${comp.nome}"
                class="competencia-slider"
            >
            <div class="nivel-display">0/10</div>
        `;
        
        grid.appendChild(item);
    });

    // Adiciona listeners aos sliders
    document.querySelectorAll('.competencia-slider').forEach(slider => {
        slider.addEventListener('input', (e) => {
            const display = e.target.nextElementSibling;
            display.textContent = `${e.target.value}/10`;
        });
    });
}

// Carregar Carreiras
async function loadCarreiras() {
    try {
        const response = await fetch(`${API_BASE}/api/carreiras`);
        const data = await response.json();
        carreiras = data.carreiras;
        renderCarreiras();
    } catch (error) {
        showToast('Erro ao carregar carreiras', 'error');
        console.error(error);
    }
}

function renderCarreiras() {
    const container = document.getElementById('carreirasList');
    container.innerHTML = '';

    if (carreiras.length === 0) {
        container.innerHTML = '<p>Nenhuma carreira disponível.</p>';
        return;
    }

    carreiras.forEach(carreira => {
        const card = document.createElement('div');
        card.className = 'carreira-card';
        card.innerHTML = `
            <h3>${carreira.nome}</h3>
            <span class="area-badge">${carreira.area}</span>
            <p>${carreira.descricao}</p>
            <p style="margin-top: 10px; font-size: 0.85rem; color: var(--text-secondary);">
                <strong>${Object.keys(carreira.competencias_necessarias).length}</strong> competências necessárias
            </p>
        `;
        container.appendChild(card);
    });
}

// Carregar Perfis
async function loadPerfis() {
    try {
        const response = await fetch(`${API_BASE}/api/perfis`);
        const data = await response.json();
        perfis = data.perfis;
        renderPerfis();
        updatePerfilSelect();
    } catch (error) {
        showToast('Erro ao carregar perfis', 'error');
        console.error(error);
    }
}

function renderPerfis() {
    const container = document.getElementById('perfisList');
    container.innerHTML = '';

    if (perfis.length === 0) {
        container.innerHTML = '<p>Nenhum perfil cadastrado ainda.</p>';
        return;
    }

    perfis.forEach(perfil => {
        const card = document.createElement('div');
        card.className = 'perfil-card';
        
        const competenciasCount = Object.keys(perfil.competencias || {}).length;
        const areasText = perfil.areas_interesse && perfil.areas_interesse.length > 0 
            ? perfil.areas_interesse.join(', ') 
            : 'Nenhuma';
        
        card.innerHTML = `
            <h3>${perfil.nome}</h3>
            ${perfil.email ? `<p style="color: var(--text-secondary); margin-bottom: 10px;">${perfil.email}</p>` : ''}
            <p><strong>Competências:</strong> ${competenciasCount}</p>
            <p><strong>Áreas de interesse:</strong> ${areasText}</p>
        `;
        container.appendChild(card);
    });
}

function updatePerfilSelect() {
    const select = document.getElementById('perfilSelect');
    select.innerHTML = '';

    if (perfis.length === 0) {
        select.innerHTML = '<option value="">Nenhum perfil cadastrado</option>';
        return;
    }

    perfis.forEach(perfil => {
        const option = document.createElement('option');
        option.value = perfil.nome;
        option.textContent = perfil.nome;
        select.appendChild(option);
    });
}

// Setup Form Cadastro
function setupFormCadastro() {
    const form = document.getElementById('formCadastro');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const competenciasData = {};
        document.querySelectorAll('.competencia-slider').forEach(slider => {
            const nome = slider.getAttribute('data-competencia');
            const valor = parseInt(slider.value);
            if (valor > 0) {
                competenciasData[nome] = valor;
            }
        });

        const areasInteresse = document.getElementById('areasInteresse').value
            .split(',')
            .map(a => a.trim())
            .filter(a => a.length > 0);

        const perfilData = {
            nome: document.getElementById('nome').value.trim(),
            email: document.getElementById('email').value.trim(),
            competencias: competenciasData,
            areas_interesse: areasInteresse
        };

        if (!perfilData.nome) {
            showToast('Nome é obrigatório', 'error');
            return;
        }

        showLoading(true);
        
        try {
            const response = await fetch(`${API_BASE}/api/perfil`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(perfilData)
            });

            const data = await response.json();

            if (response.ok) {
                showToast(data.mensagem || 'Perfil cadastrado com sucesso!');
                form.reset();
                document.querySelectorAll('.competencia-slider').forEach(slider => {
                    slider.value = 0;
                    slider.nextElementSibling.textContent = '0/10';
                });
                loadPerfis();
            } else {
                showToast(data.erro || 'Erro ao cadastrar perfil', 'error');
            }
        } catch (error) {
            showToast('Erro ao cadastrar perfil', 'error');
            console.error(error);
        } finally {
            showLoading(false);
        }
    });
}

// Setup Análise
function setupAnalise() {
    document.getElementById('btnAnalisar').addEventListener('click', async () => {
        const nomePerfil = document.getElementById('perfilSelect').value;
        
        if (!nomePerfil) {
            showToast('Selecione um perfil', 'error');
            return;
        }

        showLoading(true);

        try {
            const response = await fetch(`${API_BASE}/api/analisar/${encodeURIComponent(nomePerfil)}`);
            const data = await response.json();

            if (response.ok) {
                renderAnalise(data);
            } else {
                showToast(data.erro || 'Erro ao analisar perfil', 'error');
            }
        } catch (error) {
            showToast('Erro ao analisar perfil', 'error');
            console.error(error);
        } finally {
            showLoading(false);
        }
    });
}

function renderAnalise(data) {
    const container = document.getElementById('resultadoAnalise');
    container.style.display = 'block';
    container.innerHTML = '';

    // Resumo de Competências
    const resumoHtml = `
        <div class="resumo-competencias">
            <div class="resumo-box fortes">
                <h4>Competências Fortes (${data.resumo_competencias.fortes.length})</h4>
                ${data.resumo_competencias.fortes.map(c => 
                    `<div class="competencia-item-resumo">${c}</div>`
                ).join('') || '<p style="color: var(--text-secondary); font-size: 0.875rem;">Nenhuma competência forte identificada</p>'}
            </div>
            <div class="resumo-box medias">
                <h4>Competências Intermediárias (${data.resumo_competencias.medias.length})</h4>
                ${data.resumo_competencias.medias.map(c => 
                    `<div class="competencia-item-resumo">${c}</div>`
                ).join('') || '<p style="color: var(--text-secondary); font-size: 0.875rem;">Nenhuma competência intermediária identificada</p>'}
            </div>
            <div class="resumo-box fracas">
                <h4>Áreas de Desenvolvimento (${data.resumo_competencias.fracas.length})</h4>
                ${data.resumo_competencias.fracas.map(c => 
                    `<div class="competencia-item-resumo">${c}</div>`
                ).join('') || '<p style="color: var(--text-secondary); font-size: 0.875rem;">Nenhuma área de desenvolvimento identificada</p>'}
            </div>
        </div>
    `;

    // Recomendações
    let recomendacoesHtml = '<div class="recomendacoes-list">';
    
    data.recomendacoes.forEach(rec => {
        const trilhasHtml = rec.trilhas_aprendizado.length > 0
            ? `<ul>${rec.trilhas_aprendizado.slice(0, 5).map(t => `<li>${t}</li>`).join('')}</ul>`
            : '<p style="color: var(--text-secondary); font-size: 0.875rem;">Nenhuma trilha disponível no momento</p>';

        const areasAprHtml = rec.areas_aprimoramento.length > 0
            ? rec.areas_aprimoramento.map(area => {
                const porcentagemAtual = (area.nivel_atual / 10) * 100;
                return `
                <div class="gap-item">
                    <span style="font-weight: 600; color: var(--text-primary); min-width: 150px;">${area.competencia}</span>
                    <div class="gap-bar">
                        <div class="gap-bar-fill" style="width: ${porcentagemAtual}%"></div>
                    </div>
                    <span style="font-weight: 500; color: var(--text-secondary); white-space: nowrap;">${area.nivel_atual}/10 → ${area.nivel_desejado}/10</span>
                </div>
            `;
            }).join('')
            : '<p style="color: var(--text-secondary); font-size: 0.875rem;">Nenhuma área de aprimoramento identificada</p>';

        // Seção de vagas (apenas para carreiras com mais de 60% de compatibilidade)
        let vagasHtml = '';
        if (rec.vagas && rec.vagas.length > 0) {
            vagasHtml = `
                <div class="vagas-section">
                    <h4>💼 Vagas Disponíveis no LinkedIn</h4>
                    <div class="vagas-list">
                        ${rec.vagas.map(vaga => {
                            // Determina classe CSS para badge de tipo de trabalho
                            let tipoTrabalhoClass = 'badge-presencial';
                            if (vaga.tipo_trabalho === 'Remoto') {
                                tipoTrabalhoClass = 'badge-remoto';
                            } else if (vaga.tipo_trabalho === 'Híbrido') {
                                tipoTrabalhoClass = 'badge-hibrido';
                            }
                            
                            return `
                            <div class="vaga-card">
                                <div class="vaga-header">
                                    <h5>${vaga.titulo || 'Título não disponível'}</h5>
                                    <span class="badge-tipo-trabalho ${tipoTrabalhoClass}">${vaga.tipo_trabalho || 'Presencial'}</span>
                                </div>
                                
                                <div class="vaga-info-grid">
                                    <div class="vaga-info-item">
                                        <span class="vaga-info-label">🏢 Empresa:</span>
                                        <span class="vaga-info-value">${vaga.empresa || 'Não informada'}</span>
                                    </div>
                                    
                                    <div class="vaga-info-item">
                                        <span class="vaga-info-label">📍 Localização:</span>
                                        <span class="vaga-info-value">${vaga.localizacao || 'Não informada'}</span>
                                    </div>
                                    
                                    <div class="vaga-info-item">
                                        <span class="vaga-info-label">⏰ Tipo de Emprego:</span>
                                        <span class="vaga-info-value">${vaga.tipo_emprego || 'Não especificado'}</span>
                                    </div>
                                    
                                    <div class="vaga-info-item">
                                        <span class="vaga-info-label">💼 Senioridade:</span>
                                        <span class="vaga-info-value">${vaga.seniority || 'Não especificado'}</span>
                                    </div>
                                    
                                    ${vaga.salario && vaga.salario !== 'Não informado' ? `
                                    <div class="vaga-info-item">
                                        <span class="vaga-info-label">💰 Salário:</span>
                                        <span class="vaga-info-value salario">${vaga.salario}</span>
                                    </div>
                                    ` : ''}
                                </div>
                                
                                ${vaga.descricao ? `
                                    <div class="vaga-descricao">
                                        <p>${vaga.descricao.length > 300 ? vaga.descricao.substring(0, 300) + '...' : vaga.descricao}</p>
                                    </div>
                                ` : ''}
                                
                                ${vaga.link && vaga.link !== '#' ? `
                                    <a href="${vaga.link}" target="_blank" rel="noopener noreferrer" class="btn-vaga">
                                        Ver Vaga no LinkedIn →
                                    </a>
                                ` : ''}
                            </div>
                        `;
                        }).join('')}
                    </div>
                </div>
            `;
        }

        recomendacoesHtml += `
            <div class="recomendacao-card">
                <h3>${rec.carreira.nome}</h3>
                <span class="compatibilidade-score">${rec.compatibilidade.toFixed(1)}% Compatível</span>
                <p style="color: var(--text-secondary); margin-bottom: 20px; line-height: 1.7;">${rec.carreira.descricao}</p>
                
                <div class="areas-aprimoramento">
                    <h4>Áreas de Aprimoramento</h4>
                    ${areasAprHtml}
                </div>
                
                <div class="trilhas-list">
                    <h4>Trilhas de Aprendizado Recomendadas</h4>
                    ${trilhasHtml}
                </div>
                
                ${vagasHtml}
            </div>
        `;
    });

    recomendacoesHtml += '</div>';

    container.innerHTML = resumoHtml + recomendacoesHtml;
    
    // Scroll para o resultado
    container.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Utilitários
function showLoading(show) {
    const overlay = document.getElementById('loadingOverlay');
    if (show) {
        overlay.classList.add('active');
    } else {
        overlay.classList.remove('active');
    }
}

function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type}`;
    toast.classList.add('show');

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

