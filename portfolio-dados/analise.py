"""Reproducible didactic example using fictitious restaurant data.
Run: python analise.py / Executar: python analise.py
Requires Python 3, standard library only.
"""
import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
with sqlite3.connect(":memory:") as db:
    db.executescript("""
    CREATE TABLE servico (
        data TEXT NOT NULL,
        categoria TEXT NOT NULL,
        porcoes_preparadas INTEGER NOT NULL CHECK(porcoes_preparadas > 0),
        porcoes_vendidas INTEGER NOT NULL CHECK(porcoes_vendidas >= 0),
        custo_unitario_cent INTEGER NOT NULL CHECK(custo_unitario_cent >= 0),
        CHECK(porcoes_vendidas <= porcoes_preparadas)
    );
    """)
    with (HERE / "dados_simulados.csv").open(newline="", encoding="utf-8") as f:
        rows = [(r["data"], r["categoria"], int(r["porcoes_preparadas"]),
                 int(r["porcoes_vendidas"]), int(r["custo_unitario_cent"]))
                for r in csv.DictReader(f)]
    db.executemany("INSERT INTO servico VALUES (?, ?, ?, ?, ?)", rows)
    query = (HERE / "indicadores.sql").read_text(encoding="utf-8")
    result = db.execute(query)
    headers = [col[0] for col in result.description]
    results = result.fetchall()
    print(" | ".join(headers))
    for row in results:
        print(" | ".join(map(str, row)))
    with (HERE / "indicadores.csv").open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(headers)
        writer.writerows(results)
