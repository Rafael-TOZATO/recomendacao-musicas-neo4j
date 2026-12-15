<div align="center">
  <h1>SoundGraph — Music Discovery Engine</h1>
  <p><strong>Recomendação musical explicável com Python, Neo4j 5 e Cypher</strong></p>
  <p>Aplicação web operacional com modo de demonstração local e integração opcional com Neo4j Aura.</p>
</div>

## Produto

O SoundGraph identifica ouvintes com histórico musical semelhante e recomenda faixas que o perfil ainda não ouviu. Cada resultado apresenta artista, gênero, ano, pontuação heurística e evidências de afinidade.

A aplicação possui dois modos:
- Demo: dataset sintético em data/musicas.csv; funciona sem credenciais, chaves de API ou serviço externo.
- Neo4j Live: consultas Cypher no banco configurado por variáveis de ambiente.

O modo Demo não simula conexão com banco. Os resultados são identificados como demonstração.

## Executar localmente

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.index:app --reload
```

Abra http://127.0.0.1:8000.

Endpoints:
- GET /api/health — status e modo de execução.
- GET /api/profiles — perfis do dataset.
- GET /api/recommendations?user_id=u001&limit=8 — recomendações.

## Configurar Neo4j Aura

1. Crie ou utilize uma instância Neo4j 5.x.
2. Execute cypher/01-schema.cypher.
3. Disponibilize data/musicas.csv para o importador Neo4j e execute cypher/02-carga.cypher.
4. Configure NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD e NEO4J_DATABASE no ambiente de hospedagem.
5. Reinicie ou redeploy. O endpoint /api/health deverá indicar neo4j.

Nunca faça commit de .env, senha, token ou URI com credenciais.

## Deploy na Vercel

O projeto contém vercel.json com a API FastAPI em api/index.py e interface estática em public/. Conecte Rafael-TOZATO/recomendacao-musicas-neo4j à Vercel e configure as variáveis Neo4j somente se desejar o modo Live. Sem elas, o modo Demo permanece operacional.

## Algoritmo

1. Recupera o histórico do perfil-alvo.
2. Conta músicas compartilhadas com outros ouvintes.
3. Recupera faixas dos ouvintes semelhantes que ainda não foram ouvidas.
4. Ordena por 3 × afinidade + avaliação média + popularidade / 100.

A pontuação é heurística e serve para ordenação. Não representa probabilidade nem julgamento universal de qualidade musical.

## Skill Agensi

O SKILL.md da raiz contém a habilidade universal SoundGraph Music Recommender, acompanhada de references/ e scripts/. O ZIP de publicação é soundgraph-music-recommender-skill.zip.

## Estrutura

- api/index.py — API FastAPI e integração Neo4j opcional.
- public/index.html — interface web responsiva.
- cypher/ — schema, carga, consultas e evidências.
- data/musicas.csv — dataset sintético.
- SKILL.md — instruções universais da Skill.
- references/ e scripts/ — rubrica e recomendador local.
- AGENSI_LISTING_METADATA.md — textos do anúncio Agensi.
- vercel.json — roteamento da aplicação.

## Licença

MIT. O dataset incluído é sintético e destinado a demonstração e testes.
