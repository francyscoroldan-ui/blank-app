# Simulacion reproducible (python3 -I simulacion_afiliacion.py). CLP enteros; redondeo: half-up a entero.
# Parametros del modelo declarado (no modificados): comision 1000 meses 1-3, 500 desde mes 4, Personal 1000.
# Parametros HIPOTETICOS (no verificados): costo por dia de prueba, tasas de conversion.
def comision_mes(n):  # n = ordinal del mes pagado en esa suscripcion referida (1..)
    return 1000 if n <= 3 else 500

def libro(eventos, maduracion_dias=30):
    """eventos: lista (dia, tipo, n_mes) ; tipo 'pago' o 'reverso'. Devuelve (devengada, pagable_a_dia, revertida)."""
    pagos = {}; rev = set()
    for d, t, n in eventos:
        if t == 'pago': pagos[n] = d
        if t == 'reverso': rev.add(n)
    dev = sum(comision_mes(n) for n in pagos if n not in rev)
    return dev, {n: pagos[n] + maduracion_dias for n in pagos if n not in rev}

print("CASO 1: suscripcion pagada 6 meses sin incidentes")
print(" comision total =", sum(comision_mes(n) for n in range(1, 7)), "CLP (3x1000 + 3x500)")
print("CASO 2: contracargo del mes 2 (se revierte 1000); el contador NO se reasigna: mes 3 sigue pagando 1000, mes 4 500")
dev, _ = libro([(0,'pago',1),(30,'pago',2),(60,'pago',3),(90,'pago',4),(35,'reverso',2)])
print(" comision neta =", dev)
print("CASO 3: pausa 2 meses y reactivacion: el contador no avanza durante la pausa; mes pagado siguiente = n+1")
print("CASO 4: Personal 1000 + suscripcion misma persona: dos comisiones independientes =", 1000 + comision_mes(1))
print("CASO 5: ejemplo de cohorte 2000 referidos (NO asumir): si 100% pagara 12 meses =",
      2000*sum(comision_mes(n) for n in range(1,13)), "CLP; con retencion mensual r:")
for r in (0.9, 0.8, 0.6):
    tot = 0; vivos = 2000.0
    for n in range(1, 13):
        tot += vivos*comision_mes(n); vivos *= r
    print(f"  retencion mensual {r}: {round(tot):,} CLP en 12 meses")
print("PRUEBA GRATUITA: costo = usuarios*dias_prueba_efectivos*costo_dia  (costo_dia NO VERIFICADO; valores ilustrativos)")
for usuarios in (500, 2000, 10000):
    for dias_sem, sem in ((2, 1), (2, 4)):
        for c in (50, 200, 1000):
            print(f"  usuarios={usuarios:>6} dias/sem={dias_sem} semanas={sem} costo_dia={c:>5} -> {usuarios*dias_sem*sem*c:>12,} CLP (max si todos usan todo)")
