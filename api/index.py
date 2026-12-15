"""SoundGraph API: deterministic demo mode with optional Neo4j integration."""
from __future__ import annotations

import csv
import os
from collections import defaultdict
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "musicas.csv"

app = FastAPI(title="SoundGraph API", version="1.0.0", description="Graph-based music recommendations")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)


def load_rows() -> list[dict[str, str]]:
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file, delimiter=";"))


def local_recommendations(user_id: str, limit: int = 8) -> list[dict[str, Any]]:
    rows = load_rows()
    heard = {r["musica_id"] for r in rows if r["usuario_id"] == user_id}
    if not any(r["usuario_id"] == user_id for r in rows):
        raise HTTPException(status_code=404, detail="Perfil não encontrado no dataset de demonstração.")

    histories: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        histories[row["usuario_id"]].add(row["musica_id"])

    similar_users: dict[str, int] = {}
    for other_id, other_songs in histories.items():
        if other_id == user_id:
            continue
        common = len(heard & other_songs)
        if common:
            similar_users[other_id] = common

    candidates: dict[str, dict[str, Any]] = {}
    for row in rows:
        other_id = row["usuario_id"]
        music_id = row["musica_id"]
        if music_id in heard or other_id not in similar_users:
            continue
        item = candidates.setdefault(music_id, {
            "id": music_id,
            "title": row["titulo"],
            "artist": row["artista_nome"],
            "genre": row["genero"],
            "year": int(row["ano"]),
            "popularity": int(row["popularidade"]),
            "evidence": [],
            "score": 0.0,
        })
        affinity = similar_users[other_id]
        rating = int(row["nota"])
        item["score"] += affinity * 3 + rating + int(row["popularidade"]) / 100
        if row["usuario_nome"] not in item["evidence"]:
            item["evidence"].append(row["usuario_nome"])

    ranked = sorted(candidates.values(), key=lambda x: (-x["score"], -x["popularity"], x["title"]))
    return ranked[:limit]


def neo4j_recommendations(user_id: str, limit: int) -> list[dict[str, Any]] | None:
    uri = os.getenv("NEO4J_URI")
    username = os.getenv("NEO4J_USERNAME", "neo4j")
    password = os.getenv("NEO4J_PASSWORD")
    database = os.getenv("NEO4J_DATABASE", "neo4j")
    if not uri or not password:
        return None

    try:
        from neo4j import GraphDatabase
        query = """
        MATCH (target:Usuario {id: $user_id})-[:OUVIU]->(common:Musica)
        MATCH (similar:Usuario)-[:OUVIU]->(common)
        WHERE similar <> target
        WITH target, similar, count(DISTINCT common) AS affinity
        MATCH (similar)-[listen:OUVIU]->(candidate:Musica)
        WHERE NOT (target)-[:OUVIU]->(candidate)
        OPTIONAL MATCH (candidate)-[:CRIADA_POR]->(artist:Artista)
        OPTIONAL MATCH (candidate)-[:PERTENCE_A]->(genre:Genero)
        RETURN candidate.id AS id, candidate.titulo AS title,
               artist.nome AS artist, genre.nome AS genre,
               candidate.ano AS year, candidate.popularidade AS popularity,
               collect(DISTINCT similar.nome) AS evidence,
               (affinity * 3) + avg(coalesce(listen.nota, 0)) +
               (coalesce(candidate.popularidade, 0) / 100.0) AS score
        ORDER BY score DESC, popularity DESC
        LIMIT $limit
        """
        with GraphDatabase.driver(uri, auth=(username, password)) as driver:
            driver.verify_connectivity()
            with driver.session(database=database) as session:
                records = session.run(query, user_id=user_id, limit=limit)
                return [record.data() for record in records]
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Falha na conexão Neo4j: {type(exc).__name__}") from exc


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "public" / "index.html")


@app.get("/api/health")
def health() -> dict[str, Any]:
    configured = bool(os.getenv("NEO4J_URI") and os.getenv("NEO4J_PASSWORD"))
    mode = "neo4j" if configured else "demo"
    try:
        profiles = sorted({row["usuario_id"] for row in load_rows()})
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Dataset indisponível.") from exc
    return {"status": "ok", "service": "SoundGraph", "mode": mode, "neo4j_configured": configured, "profiles": len(profiles)}


@app.get("/api/profiles")
def profiles() -> list[dict[str, str]]:
    rows = load_rows()
    unique: dict[str, dict[str, str]] = {}
    for row in rows:
        unique[row["usuario_id"]] = {"id": row["usuario_id"], "name": row["usuario_nome"], "country": row["pais"]}
    return list(unique.values())


@app.get("/api/recommendations")
def recommendations(user_id: str = Query("u001", min_length=1), limit: int = Query(8, ge=1, le=20)) -> dict[str, Any]:
    result = neo4j_recommendations(user_id, limit)
    mode = "neo4j"
    if result is None:
        result = local_recommendations(user_id, limit)
        mode = "demo"
    return {"user_id": user_id, "mode": mode, "count": len(result), "recommendations": result}


@app.exception_handler(404)
async def not_found(_, __):
    return JSONResponse(status_code=404, content={"detail": "Recurso não encontrado."})
