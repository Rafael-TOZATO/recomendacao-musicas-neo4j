# Modelo de grafo e rubrica SoundGraph

## Entidades
| Nó | Propriedades |
|---|---|
| Usuario | id, nome, pais |
| Musica | id, titulo, ano, popularidade |
| Artista | id, nome |
| Genero | nome |

## Relacionamentos
- Usuario — OUVIU {reproducoes, nota, ultimaVez} → Musica
- Musica — CRIADA_POR → Artista
- Musica — PERTENCE_A → Genero

## Critérios de recomendação
| Sinal | Interpretação |
|---|---|
| Músicas em comum | Evidência de afinidade entre ouvintes |
| Afinidade | Contagem de músicas distintas compartilhadas |
| Avaliação | Nota registrada pelo ouvinte semelhante |
| Popularidade | Atributo do catálogo, escala 0–100 no dataset |
| Exclusão | Faixas já ouvidas pelo perfil-alvo não são recomendadas |

Pontuação: 3 × afinidade + média das avaliações + popularidade / 100.

A pontuação ordena candidatos no protótipo. Não é probabilidade, qualidade musical universal ou resultado de treinamento de machine learning.

## Segurança e integridade
- Utilizar parâmetros em consultas Cypher; nunca concatenar entrada do usuário.
- Armazenar credenciais fora do repositório e nunca incluí-las em logs.
- Restringir o usuário Neo4j às permissões necessárias.
- Executar scripts de limpeza somente em desenvolvimento e após confirmação explícita.
- Identificar quando a resposta utiliza o dataset sintético local.
