#!/usr/bin/env python3
"""Simulacion SINTETICA de procesamiento idempotente de webhooks de pago (sin red, sin cuentas reales).
Reglas: (1) clave de idempotencia = event_id del proveedor; (2) una transaccion tiene maquina de estados
monotona; (3) eventos desordenados se guardan y se aplican por secuencia; (4) reembolsos acumulados no pueden
superar el bruto; (5) nada se borra: los eventos se anexan a un registro append-only.
"""
import json
BRUTO = {"TX1": 3000}
# eventos recibidos tal como llegan (con repetidos y desordenados). seq = secuencia por transaccion.
RECIBIDOS = [
 {"event_id": "e2", "tx": "TX1", "seq": 2, "tipo": "reembolso", "monto": 1000},   # llega ANTES que el cobro
 {"event_id": "e1", "tx": "TX1", "seq": 1, "tipo": "cobro",     "monto": 3000},
 {"event_id": "e1", "tx": "TX1", "seq": 1, "tipo": "cobro",     "monto": 3000},   # webhook repetido
 {"event_id": "e3", "tx": "TX1", "seq": 3, "tipo": "reembolso", "monto": 1000},
 {"event_id": "e4", "tx": "TX1", "seq": 4, "tipo": "reembolso", "monto": 1500},   # excede el bruto acumulado -> cuarentena
 {"event_id": "e2", "tx": "TX1", "seq": 2, "tipo": "reembolso", "monto": 1000},   # repetido
]
vistos, pendientes, aplicados, cuarentena, log = set(), {}, [], [], []
estado = {"sig": 1, "reembolsado": 0, "cobrado": False}
def aplicar(e):
    if e["tipo"] == "cobro":
        estado["cobrado"] = True; aplicados.append(e); return True
    if estado["reembolsado"] + e["monto"] > BRUTO[e["tx"]]:
        cuarentena.append(e); return True      # se registra, no se aplica, alerta a revision humana
    estado["reembolsado"] += e["monto"]; aplicados.append(e); return True
for e in RECIBIDOS:
    if e["event_id"] in vistos:
        log.append(f"{e['event_id']}: DUPLICADO ignorado (idempotencia)"); continue
    vistos.add(e["event_id"]); pendientes[e["seq"]] = e
    log.append(f"{e['event_id']}: recibido seq={e['seq']}")
    while estado["sig"] in pendientes:
        ev = pendientes.pop(estado["sig"]); aplicar(ev); log.append(f"  aplicado {ev['event_id']} seq={ev['seq']} ({ev['tipo']} {ev['monto']})")
        estado["sig"] += 1
print("\n".join(log))
print("estado final:", json.dumps(estado), "| cuarentena:", [e["event_id"] for e in cuarentena], "| aplicados:", [e["event_id"] for e in aplicados])
assert estado["reembolsado"] == 2000 and [e["event_id"] for e in cuarentena] == ["e4"]
print("OK")
