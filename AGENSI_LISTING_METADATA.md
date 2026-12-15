# Agensi Listing — SoundGraph Music Recommender

## Passo 1 — Upload
Arquivo: soundgraph-music-recommender-skill.zip. O ZIP contém SKILL.md na raiz.

## Passo 2 — Detalhes

### Skill Name
SoundGraph Music Recommender

### Summary
Gera recomendações musicais explicáveis com base em afinidade entre ouvintes, histórico de reprodução e relações em grafos Neo4j. Inclui modo demonstrativo local sem API key e integração opcional com Neo4j 5.

### What it does
- Analisa históricos de audição e identifica perfis com músicas em comum.
- Recomenda faixas que o perfil ainda não ouviu.
- Classifica candidatos por afinidade, avaliação e popularidade.
- Explica as evidências que sustentam cada recomendação.
- Consulta Neo4j 5 ou executa um dataset sintético local.

### Who it's for
1. Entusiastas de música: lista de faixas alinhadas ao perfil. Teste: Recomende 5 músicas para u001 e explique por que cada uma foi selecionada.
2. Desenvolvedores Python: exemplo executável de recomendador e API. Teste: Execute o modo local e explique a pontuação dos candidatos.
3. Profissionais de dados: análise de afinidade e explicabilidade em grafos. Teste: Compare u001 e u003 pela sobreposição do histórico.
4. Equipes Neo4j: recomendações derivadas do grafo conectado. Teste: Consulte o Neo4j e recomende faixas inéditas para u001.

### Full Description
# Descoberta musical orientada por grafos

O SoundGraph transforma relações de audição em recomendações rastreáveis. A habilidade identifica ouvintes com gostos semelhantes, localiza faixas ainda não ouvidas e explica quais conexões sustentam cada resultado.

## Recursos
- Identificação de ouvintes com músicas compartilhadas.
- Recomendação de faixas inéditas para o perfil consultado.
- Ordenação heurística por afinidade, avaliação e popularidade.
- Evidências associadas aos ouvintes que contribuíram para a recomendação.
- Modo demonstrativo com dataset sintético e integração opcional com Neo4j 5.

## Como funciona
A habilidade recupera o histórico do perfil-alvo, calcula a sobreposição com outros ouvintes, coleta faixas candidatas e exclui músicas já ouvidas. A pontuação de referência é 3 × afinidade + avaliação média + popularidade / 100.

## Privacidade e transparência
O modo local não exige API key. Para dados próprios, configure uma instância Neo4j e forneça as variáveis de ambiente no runtime. O dataset que acompanha o pacote é sintético. A pontuação é heurística, não representa probabilidade de preferência. A habilidade não afirma disponibilidade em streaming sem verificação externa.

### Technical details
FastAPI, Python 3.12, Neo4j Python Driver 5.x, Neo4j 5.x, Cypher, importador idempotente, dataset CSV delimitado por ponto e vírgula, interface HTML/CSS/JavaScript responsiva, endpoints REST /api/health, /api/profiles e /api/recommendations. Modo Demo sem dependências externas de dados; modo Live por variáveis NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD e NEO4J_DATABASE. Deploy compatível com Vercel Functions.

## Passo 3 — See it in action

### The request
Recomende 5 músicas para o perfil u001. Mostre artista, gênero, ano, pontuação e quais ouvintes sustentam cada recomendação. Não recomende faixas já ouvidas e informe se os dados vieram do modo demonstração ou de um Neo4j conectado.

### The result
# Recomendações SoundGraph — perfil Ana

**Fonte:** modo demonstração local com dataset sintético. **Perfil:** u001 — Ana, Brasil. **Histórico:** Midnight City, Electric Feel e The Less I Know the Better.

| Ordem | Música | Artista | Gênero | Ano | Evidência |
|---:|---|---|---|---:|---|
| 1 | Instant Crush | Daft Punk | Electropop | 2013 | Bruno, Diego e Elisa registraram a faixa; os três compartilham ao menos uma música com Ana. |
| 2 | Sweet Disposition | The Temper Trap | Indie Rock | 2009 | Carla e Elisa registraram a faixa; Carla compartilha músicas com Ana. |
| 3 | Lisztomania | Phoenix | Indie Rock | 2009 | Diego registrou a faixa e compartilha Electric Feel com Ana. |

**Interpretação:** o mecanismo procura outros ouvintes que compartilham músicas com Ana. Em seguida, recupera faixas registradas por esses perfis e remove o histórico já conhecido. A afinidade aumenta com a quantidade de músicas compartilhadas; avaliação e popularidade ajudam a ordenar os candidatos.

**Limite:** catálogo e históricos sintéticos. As recomendações ilustram o algoritmo e não representam preferências reais nem disponibilidade em plataformas de streaming.

**Próximos passos técnicos:** conectar uma instância Neo4j 5, importar dados autorizados, configurar variáveis de ambiente seguras e confirmar o modo neo4j em /api/health.

## Passo 4 — Compatibility
Padrão universal SKILL.md. Compatível com Claude Code, Codex CLI, Cursor, VS Code Copilot, Gemini CLI e agentes compatíveis com Agent Skills, desde que tenham acesso aos arquivos do pacote. Consultas remotas exigem rede e variáveis Neo4j.

## Passo 5 — Pricing, tags e permissions
- Pricing Model: One-time.
- Preço sugerido: US$ 7,00.
- Tags: music recommendation, Neo4j, graph database, Cypher, Python, data analysis, recommender system.
- Category: Data / Developer Tools.
- Requires: Python 3.10+ para o script local; Neo4j 5.x somente para modo Live.
- Optional: Instância Neo4j Aura ou Neo4j autogerenciado.
- Note for buyers: O modo Demo funciona sem conta externa ou chave de API. Para dados próprios, conecte Neo4j e configure variáveis de ambiente fora do chat.
- Tools Used: Read Files, Terminal / Shell, Network Access somente para Neo4j remoto.
- Needs access to: Nenhuma conta obrigatória no modo Demo. Neo4j somente no modo Live.
- Other tool: neo4j.com.
- File Scopes: SKILL.md, references/**, scripts/**, data/**.
- Permissions notes: Não solicita credenciais no chat. Não executa operações destrutivas automaticamente.

## FAQ
**Precisa de API key?** Não. O modo local usa o dataset sintético incluído. Neo4j é opcional.
**Os dados são reais?** Não. O dataset é sintético e serve para demonstração.
**Como conectar banco próprio?** Configure NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD e NEO4J_DATABASE como variáveis de ambiente seguras.
**A pontuação representa chance de gostar?** Não. É uma regra heurística de ordenação.
