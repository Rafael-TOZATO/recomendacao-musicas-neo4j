"""SoundGraph API: local demo with an optional, verified Neo4j backend."""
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
app = FastAPI(title="SoundGraph API", version="1.1.0", description="Graph-based music recommendations")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["GET"], allow_headers=["*"])

def load_rows() -> list[dict[str, str]]:
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file, delimiter=";"))

def neo4j_configured() -> bool:
    return bool(os.getenv("NEO4J_URI") and os.getenv("NEO4J_PASSWORD"))

def _driver():
    from neo4j import GraphDatabase
    return GraphDatabase.driver(
        os.environ["NEO4J_URI"],
        auth=(os.getenv("NEO4J_USERNAME", "neo4j"), os.environ["NEO4J_PASSWORD"]),
        connection_timeout=8,
        max_connection_lifetime=300,
    )

def local_recommendations(user_id: str, limit: int = 8) -> list[dict[str, Any]]:
    rows = load_rows()
    heard = {r["musica_id"] for r in rows if r["usuario_id"] == user_id}
    if not any(r["usuario_id"] == user_id for r in rows):
        raise HTTPException(status_code=404, detail="Perfil não encontrado no dataset de demonstração.")
    histories: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        histories[row["usuario_id"]].add(row["musica_id"])
    similar_users = {
        other_id: len(heard & other_songs)
        for other_id, other_songs in histories.items()
        if other_id != user_id and heard & other_songs
    }
    candidates: dict[str, dict[str, Any]] = {}
    for row in rows:
        other_id, music_id = row["usuario_id"], row["musica_id"]
        if music_id in heard or other_id not in similar_users:
            continue
        item = candidates.setdefault(music_id, {
            "id": music_id, "title": row["titulo"], "artist": row["artista_nome"],
            "genre": row["genero"], "year": int(row["ano"]),
            "popularity": int(row["popularidade"]), "evidence": [], "score": 0.0,
        })
        item["score"] += similar_users[other_id] * 3 + int(row["nota"]) + int(row["popularidade"]) / 100
        if row["usuario_nome"] not in item["evidence"]:
            item["evidence"].append(row["usuario_nome"])
    ranked = sorted(candidates.values(), key=lambda x: (-x["score"], -x["popularity"], x["title"]))
    return ranked[:limit]

RECOMMENDATION_QUERY = """
MATCH (target:Usuario {id: $user_id})-[:OUVIU]->(common:Musica)
MATCH (similar:Usuario)-[:OUVIU]->(common)
WHERE similar <> target
WITH target, similar, count(DISTINCT common) AS affinity
MATCH (similar)-[listen:OUVIU]->(candidate:Musica)
WHERE NOT (target)-[:OUVIU]->(candidate)
OPTIONAL MATCH (candidate)-[:CRIADA_POR]->(artist:Artista)
OPTIONAL MATCH (candidate)-[:PERTENCE_A]->(genre:Genero)
WITH candidate, artist, genre,
     collect(DISTINCT similar.nome) AS evidence,
     sum(affinity * 3 + coalesce(listen.nota, 0) +
         coalesce(candidate.popularidade, 0) / 100.0) AS score
RETURN candidate.id AS id, candidate.titulo AS title,
       artist.nome AS artist, genre.nome AS genre,
       candidate.ano AS year, candidate.popularidade AS popularity,
       evidence, score
ORDER BY score DESC, popularity DESC, title ASC
LIMIT $limit
"""

def neo4j_recommendations(user_id: str, limit: int) -> list[dict[str, Any]] | None:
    if not neo4j_configured():
        return None
    try:
        with _driver() as driver:
            driver.verify_connectivity()
            with driver.session(database=os.getenv("NEO4J_DATABASE", "neo4j")) as session:
                records = session.run(RECOMMENDATION_QUERY, user_id=user_id, limit=limit)
                return [record.data() for record in records]
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Banco Neo4j configurado, mas indisponível: {type(exc).__name__}.") from exc

def neo4j_profiles() -> list[dict[str, str]] | None:
    if not neo4j_configured():
        return None
    try:
        with _driver() as driver:
            driver.verify_connectivity()
            with driver.session(database=os.getenv("NEO4J_DATABASE", "neo4j")) as session:
                records = session.run("MATCH (u:Usuario) RETURN u.id AS id, u.nome AS name, u.pais AS country ORDER BY name")
                return [record.data() for record in records]
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Não foi possível consultar perfis no Neo4j: {type(exc).__name__}.") from exc

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "public" / "index.html")

@app.get("/api/health")
def health() -> dict[str, Any] | JSONResponse:
    if neo4j_configured():
        try:
            with _driver() as driver:
                driver.verify_connectivity()
                with driver.session(database=os.getenv("NEO4J_DATABASE", "neo4j")) as session:
                    profile_count = session.run("MATCH (u:Usuario) RETURN count(u) AS total").single()["total"]
            return {"status": "ok", "service": "SoundGraph", "mode": "neo4j",
                    "neo4j_configured": True, "neo4j_connected": True, "profiles": profile_count}
        except Exception as exc:
            return JSONResponse(status_code=503, content={
                "status": "degraded", "service": "SoundGraph", "mode": "neo4j",
                "neo4j_configured": True, "neo4j_connected": False, "error": type(exc).__name__,
            })
    try:
        profile_count = len({row["usuario_id"] for row in load_rows()})
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Dataset de demonstração indisponível.") from exc
    return {"status": "ok", "service": "SoundGraph", "mode": "demo",
            "neo4j_configured": False, "neo4j_connected": False, "profiles": profile_count}

@app.get("/api/profiles")
def profiles() -> list[dict[str, str]]:
    live_profiles = neo4j_profiles()
    if live_profiles is not None:
        return live_profiles
    unique: dict[str, dict[str, str]] = {}
    for row in load_rows():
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
