#!/usr/bin/env python3
"""Local SoundGraph recommender; Python standard library only."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def recommend(csv_path: Path, user_id: str, limit: int = 8):
    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file, delimiter=";"))
    history = {row["musica_id"] for row in rows if row["usuario_id"] == user_id}
    if not any(row["usuario_id"] == user_id for row in rows):
        raise ValueError(f"Perfil não encontrado: {user_id}")
    listened = defaultdict(set)
    for row in rows:
        listened[row["usuario_id"]].add(row["musica_id"])
    affinity = {
        other: len(history & songs)
        for other, songs in listened.items()
        if other != user_id and history & songs
    }
    candidates = {}
    for row in rows:
        other, music_id = row["usuario_id"], row["musica_id"]
        if music_id in history or other not in affinity:
            continue
        item = candidates.setdefault(music_id, {
            "id": music_id, "title": row["titulo"], "artist": row["artista_nome"],
            "genre": row["genero"], "year": int(row["ano"]),
            "popularity": int(row["popularidade"]), "evidence": [], "score": 0.0,
        })
        item["score"] += affinity[other] * 3 + int(row["nota"]) + int(row["popularidade"]) / 100
        if row["usuario_nome"] not in item["evidence"]:
            item["evidence"].append(row["usuario_nome"])
    return sorted(candidates.values(), key=lambda x: (-x["score"], -x["popularity"], x["title"]))[:limit]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path(__file__).parents[1] / "data" / "musicas.csv")
    parser.add_argument("--user", default="u001")
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    print(json.dumps(recommend(args.csv, args.user, max(1, min(args.limit, 20))), ensure_ascii=False, indent=2))
