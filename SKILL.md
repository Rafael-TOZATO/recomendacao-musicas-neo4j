---
name: SoundGraph Music Recommender
description: Gera recomendações musicais explicáveis usando afinidade entre ouvintes, histórico de reprodução e relações em grafos Neo4j, com modo demonstrativo local.
version: 1.1.0
author: Rafael Ornelas Tozato
tags:
  - music-recommendation
  - neo4j
  - graph-database
  - cypher
  - recommender-system
---

# SoundGraph Music Recommender

## Objetivo
Transformar um perfil de escuta em recomendações musicais justificáveis. A habilidade identifica ouvintes semelhantes, recupera faixas ainda não ouvidas pelo perfil-alvo e ordena resultados por afinidade, avaliação e popularidade.

## Quando ativar
Ative quando o usuário solicitar recomendações musicais, análise de afinidade entre ouvintes, explicação de recomendações, exploração do catálogo SoundGraph ou consultas Cypher relacionadas ao modelo deste projeto.

## Requisitos e limites
- O pacote inclui dataset sintético em `data/musicas.csv`.
- O algoritmo local requer Python 3.10+ e não requer API key.
- A integração com banco real requer Neo4j 5.x e as variáveis `NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD` e opcionalmente `NEO4J_DATABASE`.
- Não solicite nem exponha senhas no chat. Oriente a configuração de segredos no ambiente de execução.
- Não afirme disponibilidade em streaming ou links de reprodução verificados sem consultar fonte apropriada.
- O dataset é sintético. Não apresente perfis, avaliações ou resultados como dados reais.
- Se o banco não estiver configurado, identifique os resultados como demonstração local. Se estiver parcialmente configurado ou indisponível, informe a falha; não faça fallback silencioso para dados sintéticos.

## Fluxo operacional

### 1. Identificar o contexto
Determine o identificador do perfil e a quantidade de resultados. Se o usuário não indicar um perfil, utilize u001 e deixe claro que é um exemplo. Não invente histórico de audição.

### 2. Selecionar a fonte
1. Se a API SoundGraph estiver acessível, consulte GET /api/health.
2. Se mode for neo4j e neo4j_connected for true, utilize a integração conectada e informe que a consulta ocorreu no banco.
3. Se mode for demo, utilize o dataset local e identifique a resposta como demonstração.
4. Se o banco estiver configurado, mas indisponível, informe o erro de serviço e não apresente resultados demo como se fossem live.
5. Se a API não estiver acessível, utilize scripts/recommend.py somente quando o dataset estiver disponível.

### 3. Calcular afinidade
1. Recuperar as músicas ouvidas pelo perfil-alvo.
2. Identificar outros usuários que ouviram ao menos uma música em comum.
3. Calcular afinidade pela quantidade de músicas distintas compartilhadas.
4. Coletar faixas dos usuários semelhantes que ainda não constam no histórico do alvo.
5. Calcular a pontuação por contribuição: 3 × afinidade + avaliação + popularidade / 100.
6. Somar as contribuições dos ouvintes semelhantes e ordenar por pontuação decrescente, popularidade decrescente e título crescente.

A pontuação é heurística, não probabilidade estatística nem avaliação universal de qualidade musical.

### 4. Entregar recomendações
Apresente posição, faixa, artista, gênero, ano, pontuação e evidências de afinidade. Explique quais ouvintes sustentam cada recomendação. Diferencie dados de demonstração e dados consultados no Neo4j conectado.

### 5. Importação opcional
Para carregar o dataset incluído em uma instância Neo4j 5, configure as variáveis de ambiente no runtime local e execute `python scripts/import_neo4j.py`. O importador cria constraints e faz upsert idempotente. Não solicite que o usuário envie senhas pelo chat. O arquivo `cypher/02-carga.cypher` também oferece carga pelo Neo4j Browser usando a URL pública do CSV.

### 6. Validar limitações
- Exclua faixas já ouvidas pelo perfil-alvo.
- Não fabrique artistas, gêneros, anos, avaliações ou evidências.
- Se não houver candidatos, informe que o grafo não encontrou recomendações.
- Se a conexão falhar, não simule uma consulta bem-sucedida ao banco.
- Não execute comandos destrutivos sem solicitação explícita e confirmação contextual.

## Exemplos de solicitação
- Recomende 5 músicas para u001 e explique as evidências.
- Compare u001 e u003 pela sobreposição de músicas ouvidas.
- Explique por que m004 aparece como recomendação para u001.
- Revise uma consulta Cypher e verifique se exclui músicas já ouvidas.

## Recursos do pacote
- references/modelo-e-rubrica.md: modelo do grafo, algoritmo e critérios.
- scripts/recommend.py: recomendador local sem dependências externas.
- scripts/import_neo4j.py: importador idempotente do CSV para Neo4j 5.
- data/musicas.csv: dataset sintético de demonstração.

## Compatibilidade
Padrão universal SKILL.md. Compatível com agentes que carregam instruções de habilidades e leem arquivos locais. Consultas remotas exigem conectividade e variáveis Neo4j configuradas. Não exige chave de API de LLM.
