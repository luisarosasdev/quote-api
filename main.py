import sqlite3
from fastapi import FastAPI

app = FastAPI()
DB = "cotizaciones.db"

paquetes = {"basic": 25, "standard": 55, "premium": 110}

def recomendar_paquete(horas_mes):
    if horas_mes > 40:
        return "premium"
    elif horas_mes >= 20:
        return "standard"
    else:
        return "basic"

def crear_tabla():
    con = sqlite3.connect(DB)
    con.execute("""
        CREATE TABLE IF NOT EXISTS cotizaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            horas REAL,
            paquete TEXT,
            precio INTEGER
        )
    """)
    con.commit()
    con.close()

def guardar(horas, paquete, precio):
    con = sqlite3.connect(DB)
    con.execute(
        "INSERT INTO cotizaciones (horas, paquete, precio) VALUES (?, ?, ?)",
        (horas, paquete, precio),
    )
    con.commit()
    con.close()

def leer_todas():
    con = sqlite3.connect(DB)
    filas = con.execute(
        "SELECT id, horas, paquete, precio FROM cotizaciones ORDER BY id DESC"
    ).fetchall()
    con.close()
    return [{"id": f[0], "horas": f[1], "paquete": f[2], "precio": f[3]} for f in filas]

crear_tabla()

@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}

@app.get("/cotizar")
def cotizar(horas: float):
    paquete = recomendar_paquete(horas)
    precio = paquetes[paquete]
    guardar(horas, paquete, precio)
    return {"horas": horas, "paquete": paquete, "precio": precio}

@app.get("/historial")
def historial():
    return leer_todas()