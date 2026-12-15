// Carga compatível com Neo4j AuraDB: o CSV está hospedado no repositório público.
// Execute após cypher/01-schema.cypher no Neo4j Browser.
LOAD CSV WITH HEADERS FROM
  'https://raw.githubusercontent.com/Rafael-TOZATO/recomendacao-musicas-neo4j/main/data/musicas.csv'
AS row FIELDTERMINATOR ';'
MERGE (u:Usuario {id: row.usuario_id})
  SET u.nome = row.usuario_nome, u.pais = row.pais
MERGE (m:Musica {id: row.musica_id})
  SET m.titulo = row.titulo, m.ano = toInteger(row.ano), m.popularidade = toInteger(row.popularidade)
MERGE (a:Artista {id: row.artista_id})
  SET a.nome = row.artista_nome
MERGE (g:Genero {nome: row.genero})
MERGE (u)-[o:OUVIU]->(m)
  SET o.reproducoes = toInteger(row.reproducoes), o.nota = toInteger(row.nota), o.ultimaVez = date(row.ultima_vez)
MERGE (m)-[:CRIADA_POR]->(a)
MERGE (m)-[:PERTENCE_A]->(g);
