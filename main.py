from fastapi import FastAPI

app = FastAPI()

paquetes = {"basic": 25, "standard": 55, "premium": 110}

def recomendar_paquete(horas_mes):
    if horas_mes > 40:
        return "premium"
    elif horas_mes >= 20:
        return "standard"
    else:
        return "basic"

@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}

@app.get("/cotizar")
def cotizar(horas: float):
    paquete = recomendar_paquete(horas)
    return {"horas": horas, "paquete": paquete, "precio": paquetes[paquete]}