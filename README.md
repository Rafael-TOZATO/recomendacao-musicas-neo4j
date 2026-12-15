<div align="center">
  <img src="./soundgraph_01_visao_geral.gif" alt="SoundGraph — Music Discovery Engine" width="100%" />

  <br><br>

  <img src="https://img.shields.io/badge/Neo4j-5.x-008CC1?style=flat-square&logo=neo4j&logoColor=white" alt="Neo4j 5" />
  <img src="https://img.shields.io/badge/Cypher-Query%20Language-4581C3?style=flat-square" alt="Cypher" />
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/FastAPI-API-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Vercel-Production-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel Production" />
  <img src="https://img.shields.io/badge/Agensi-Skill-2563EB?style=flat-square" alt="Agensi Skill" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=flat-square" alt="Licença MIT" />

  <br>

  [![Quality Gate](https://img.shields.io/github/actions/workflow/status/Rafael-TOZATO/recomendacao-musicas-neo4j/quality-gate.yml?branch=main&label=Quality%20Gate&style=for-the-badge)](https://github.com/Rafael-TOZATO/recomendacao-musicas-neo4j/actions/workflows/quality-gate.yml)
  [![Secret Scan](https://img.shields.io/github/actions/workflow/status/Rafael-TOZATO/recomendacao-musicas-neo4j/gitleaks.yml?branch=main&label=Secret%20Scan&style=for-the-badge)](https://github.com/Rafael-TOZATO/recomendacao-musicas-neo4j/actions/workflows/gitleaks.yml)
</div>

<div align="center">
  <h1>SoundGraph — Music Discovery Engine</h1>
  <p><strong>Recomendação musical explicável com Python, Neo4j 5 e Cypher</strong></p>
  <p>Aplicação web com modo de demonstração local e integração opcional com Neo4j Aura.</p>
</div>

## Produto

O SoundGraph identifica ouvintes com histórico musical semelhante e recomenda faixas que o perfil ainda não ouviu. Cada resultado apresenta artista, gênero, ano, pontuação heurística e evidências de afinidade.

- **Demo:** dataset sintético em `data/musicas.csv`; funciona sem credenciais ou serviço externo.
- **Neo4j Live:** utiliza consultas Cypher em uma instância Neo4j 5 configurada por variáveis de ambiente.
- O modo ativo é exibido pela interface e pelo endpoint `/api/health`.

O dataset incluído é sintético e não representa ouvintes reais.

## Executar localmente

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.index:app --reload
```

Abra http://127.0.0.1:8000.

### Endpoints

- `GET /api/health` — status, modo ativo e conectividade Neo4j.
- `GET /api/profiles` — perfis da fonte ativa.
- `GET /api/recommendations?user_id=u001&limit=8` — recomendações explicáveis.

## Configurar Neo4j AuraDB

1. Crie uma instância Neo4j AuraDB Free ou utilize uma instância Neo4j 5 existente.
2. Configure localmente `NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD` e `NEO4J_DATABASE`.
3. Importe o dataset de demonstração executando `python scripts/import_neo4j.py`. O importador cria constraints e importa os registros de forma idempotente.
4. Alternativamente, execute `cypher/01-schema.cypher` e `cypher/02-carga.cypher` no Neo4j Browser. A carga utiliza a URL pública do CSV e é compatível com AuraDB.
5. Cadastre as mesmas variáveis como segredos de produção na Vercel e faça um redeploy.
6. Confirme em `/api/health` os valores `mode: neo4j` e `neo4j_connected: true`.

Se o Neo4j estiver parcialmente configurado ou indisponível, a API retorna HTTP 503. Ela não apresenta silenciosamente resultados sintéticos como se fossem dados reais.

**Segurança:** nunca faça commit de `.env`, senhas, tokens ou URIs com credenciais. Utilize variáveis de ambiente criptografadas na hospedagem.

## Deploy na Vercel

O projeto contém `vercel.json` com a API FastAPI em `api/index.py` e interface estática em `public/`. Conecte o repositório à Vercel. Sem variáveis Neo4j, o modo Demo permanece disponível; com as quatro variáveis válidas, o serviço consulta o banco conectado.

## Algoritmo

1. Recupera o histórico do perfil-alvo.
2. Conta músicas distintas compartilhadas com outros ouvintes.
3. Recupera faixas dos ouvintes semelhantes que ainda não foram ouvidas pelo alvo.
4. Soma a contribuição de afinidade, avaliação e popularidade por ouvinte semelhante.
5. Ordena por pontuação decrescente, popularidade decrescente e título.

A pontuação é heurística e serve para ordenação. Não representa probabilidade de preferência.

## Testes e qualidade

```bash
pytest -q
python -m compileall -q api scripts tests
```

O GitHub Actions executa validação da aplicação, do pacote Skill e dos arquivos essenciais. O Gitleaks verifica a presença de segredos.

## Skill Agensi

O `SKILL.md` da raiz contém a habilidade universal SoundGraph Music Recommender. O pacote inclui referências, recomendador local, importador Neo4j e dataset sintético. O arquivo de anúncio é `AGENSI_LISTING_METADATA.md`.

## Estrutura

- `api/index.py` — API FastAPI e integração Neo4j.
- `public/index.html` — interface web responsiva.
- `cypher/` — schema, carga e consultas.
- `data/musicas.csv` — dataset sintético.
- `SKILL.md` — instruções universais da habilidade.
- `references/` — modelo de grafo e rubrica.
- `scripts/recommend.py` — recomendador local.
- `scripts/import_neo4j.py` — importador idempotente para Neo4j.
- `AGENSI_LISTING_METADATA.md` — conteúdo do anúncio.
- `vercel.json` — roteamento da Vercel.

## Licença

MIT. O dataset incluído é sintético e destinado a demonstração e testes.
