#!/usr/bin/env python3
"""Import the bundled semicolon-delimited dataset into a Neo4j 5 database."""
from __future__ import annotations
import csv
import os
from pathlib import Path
from neo4j import GraphDatabase

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "musicas.csv"
SCHEMA = [
    "CREATE CONSTRAINT usuario_id_unico IF NOT EXISTS FOR (u:Usuario) REQUIRE u.id IS UNIQUE",
    "CREATE CONSTRAINT musica_id_unico IF NOT EXISTS FOR (m:Musica) REQUIRE m.id IS UNIQUE",
    "CREATE CONSTRAINT artista_id_unico IF NOT EXISTS FOR (a:Artista) REQUIRE a.id IS UNIQUE",
    "CREATE CONSTRAINT genero_nome_unico IF NOT EXISTS FOR (g:Genero) REQUIRE g.nome IS UNIQUE",
]
UPSERT = """
UNWIND $rows AS row
MERGE (u:Usuario {id: row.usuario_id})
SET u.nome = row.usuario_nome, u.pais = row.pais
MERGE (m:Musica {id: row.musica_id})
SET m.titulo = row.titulo, m.ano = toInteger(row.ano), m.popularidade = toInteger(row.popularidade)
MERGE (a:Artista {id: row.artista_id})
SET a.nome = row.artista_nome
MERGE (g:Genero {nome: row.genero})
MERGE (u)-[o:OUVIU]->(m)
SET o.reproducoes = toInteger(row.reproducoes), o.nota = toInteger(row.nota),
    o.ultimaVez = date(row.ultima_vez)
MERGE (m)-[:CRIADA_POR]->(a)
MERGE (m)-[:PERTENCE_A]->(g)
RETURN count(*) AS imported
"""

def main() -> None:
    uri = os.environ.get("NEO4J_URI")
    password = os.environ.get("NEO4J_PASSWORD")
    username = os.environ.get("NEO4J_USERNAME", "neo4j")
    database = os.environ.get("NEO4J_DATABASE", "neo4j")
    if not uri or not password:
        raise SystemExit("Configure NEO4J_URI e NEO4J_PASSWORD no ambiente antes da importação.")
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    if not rows:
        raise SystemExit("O arquivo CSV não contém registros.")
    with GraphDatabase.driver(uri, auth=(username, password), connection_timeout=10) as driver:
        driver.verify_connectivity()
        with driver.session(database=database) as session:
            for statement in SCHEMA:
                session.run(statement).consume()
            result = session.run(UPSERT, rows=rows).single()
            session.run("CREATE INDEX musica_popularidade IF NOT EXISTS FOR (m:Musica) ON (m.popularidade)").consume()
    print(f"Importação concluída: {result['imported']} registros processados.")
    print("Importação idempotente: reexecutar atualiza os nós e relacionamentos existentes.")

if __name__ == "__main__":
    main()
