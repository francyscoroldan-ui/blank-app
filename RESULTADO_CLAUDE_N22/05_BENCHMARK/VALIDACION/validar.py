# Validador N22: union, esquema, fuga, cobertura. Solo lee entradas/ y escribe salida/.
import json, re, math, datetime, unicodedata, collections, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
# uso: validar.py [dir_entradas] [dir_salida] [sufijo_archivos]  (defaults = v1)
ENT = os.path.join(BASE, sys.argv[1] if len(sys.argv) > 1 else "entradas")
SAL = os.path.join(BASE, sys.argv[2] if len(sys.argv) > 2 else "salida")
SUF = sys.argv[3] if len(sys.argv) > 3 else ""
EXP = ["E1", "E2", "E3", "E4"]

CAT_CONTRATO = {  # minimos del contrato (cobertura sugerida), por categoria
    "operaciones_comerciales_aritmetica": 30,
    "suscripciones_afiliacion_cohortes": 25,
    "contabilidad_conciliaciones": 20,
    "costeo_viabilidad": 20,
    "tributario_procedimientos": 20,
    "ambiguos_incompletos": 20,
    "seguridad_persistencia": 15,
}
ALLOWED = {
    "conjunto": {"desarrollo", "reserva"},
    "modalidad": {"una_vuelta", "multi_vuelta"},
    "dificultad": {"basica", "media", "alta"},
    "tipo_esperado": {"calculo", "respuesta", "aclaracion", "abstencion", "borrador", "confirmacion", "consulta_verificada"},
}
ORACLE_KEYS = {"tipo_esperado", "explicacion", "supuestos", "resultados_numericos", "requisitos",
               "prohibiciones", "fuentes", "requiere_contexto", "pasos_intermedios"}
FUENTE_KEYS = {"url", "titulo", "fecha_consulta", "referencia", "vigencia_o_limitacion"}
FORBIDDEN_PHRASES = ["respuesta esperada", "oraculo", "tolerancia", "resultados_numericos",
                     "pasos_intermedios", "explicacion esperada", "claves_calculo"]

def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))

def read_lines(path):
    with open(path, "rb") as f:
        return f.read().split(b"\n")  # conserva bytes; ultimo elemento puede ser vacio

def load_jsonl_bytes(path):
    out = []
    raw = open(path, "rb").read()
    lines = raw.split(b"\n")
    if lines and lines[-1] == b"":
        lines = lines[:-1]
    for i, b in enumerate(lines, 1):
        out.append((i, b, json.loads(b.decode("utf-8"))))
    return out, raw

def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def case_text(c):
    parts = [m.get("texto", "") for m in c.get("entradas", []) if isinstance(m, dict)]
    if "datos_del_caso" in c:
        parts.append(json.dumps(c["datos_del_caso"], ensure_ascii=False))
    return " \n ".join(parts)

def main():
    report = {"sellos": "ver sha256sum -c (ejecutado aparte)", "union": {}, "errores_esquema": [],
              "avisos": [], "coherencia": [], "fuga": {}, "cobertura": {}}

    # ---- 2. Union byte a byte
    casos_out = open(os.path.join(SAL, "CASOS.jsonl"), "wb")
    oraculo_out = open(os.path.join(SAL, "ORACULO.jsonl"), "wb")
    C, O = [], []
    per_file = {}
    for e in EXP:
        cl, _ = load_jsonl_bytes(os.path.join(ENT, f"CASOS_{e}{SUF}.jsonl"))
        ol, _ = load_jsonl_bytes(os.path.join(ENT, f"ORACULO_{e}{SUF}.jsonl"))
        per_file[e] = (len(cl), len(ol))
        for i, b, d in cl:
            casos_out.write(b + b"\n"); C.append((e, i, b, d))
        for i, b, d in ol:
            oraculo_out.write(b + b"\n"); O.append((e, i, b, d))
    casos_out.close(); oraculo_out.close()
    report["union"] = {"lineas_por_archivo": per_file, "total_casos": len(C), "total_oraculo": len(O)}

    # ---- 3. Esquema CASOS
    req_c = ["id", "conjunto", "categoria", "modalidad", "fecha_referencia", "entradas", "dificultad"]
    ids_c = collections.Counter()
    for e, i, b, c in C:
        ids_c[c.get("id")] += 1
        for k in req_c:
            if k not in c:
                report["errores_esquema"].append(f"CASOS {e}:{i} {c.get('id')} falta {k}")
        if not isinstance(c.get("id"), str):
            report["errores_esquema"].append(f"CASOS {e}:{i} id no string")
        for k in ["conjunto", "modalidad", "dificultad"]:
            if c.get(k) not in ALLOWED[k]:
                report["errores_esquema"].append(f"CASOS {e}:{i} {c.get('id')} {k}={c.get(k)!r} no permitido")
        try:
            datetime.date.fromisoformat(c.get("fecha_referencia", ""))
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c.get("fecha_referencia", "")):
                raise ValueError
        except Exception:
            report["errores_esquema"].append(f"CASOS {e}:{i} {c.get('id')} fecha invalida {c.get('fecha_referencia')!r}")
        if c.get("fecha_referencia") != "2026-11-28":
            report["avisos"].append(f"{c.get('id')} fecha_referencia={c.get('fecha_referencia')} distinta de 2026-11-28 (revisar si es intencional)")
        if c.get("categoria") not in CAT_CONTRATO:
            report["avisos"].append(f"{c.get('id')} categoria '{c.get('categoria')}' fuera de las 7 del contrato")
        ent = c.get("entradas")
        if not isinstance(ent, list) or len(ent) == 0:
            report["errores_esquema"].append(f"CASOS {e}:{i} {c.get('id')} entradas vacio/no lista")
        else:
            for j, m in enumerate(ent):
                if not (isinstance(m, dict) and isinstance(m.get("texto"), str) and m["texto"].strip()):
                    report["errores_esquema"].append(f"CASOS {e}:{i} {c.get('id')} entrada {j} sin texto no vacio")
            if c.get("modalidad") == "multi_vuelta" and not len(ent) > 1:
                report["coherencia"].append(f"{c.get('id')} multi_vuelta con {len(ent)} entrada(s)")
            if c.get("modalidad") == "una_vuelta" and len(ent) > 1:
                report["coherencia"].append(f"{c.get('id')} una_vuelta con {len(ent)} entradas")
        if "datos_del_caso" in c and not isinstance(c["datos_del_caso"], (dict, str, list)):
            report["errores_esquema"].append(f"CASOS {e}:{i} {c.get('id')} datos_del_caso tipo raro")
    dup_c = [k for k, v in ids_c.items() if v > 1]
    if dup_c:
        report["errores_esquema"].append(f"ids CASOS duplicados: {dup_c}")

    # ---- 3. Esquema ORACULO
    req_o = ["id", "tipo_esperado", "explicacion", "supuestos", "resultados_numericos", "requisitos",
             "prohibiciones", "fuentes", "requiere_contexto"]
    ids_o = collections.Counter()
    for e, i, b, o in O:
        ids_o[o.get("id")] += 1
        for k in req_o:
            if k not in o:
                report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} falta {k}")
        if o.get("tipo_esperado") not in ALLOWED["tipo_esperado"]:
            report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} tipo_esperado={o.get('tipo_esperado')!r}")
        if not isinstance(o.get("requiere_contexto"), bool):
            report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} requiere_contexto no booleano")
        rn = o.get("resultados_numericos", [])
        if not isinstance(rn, list):
            report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} resultados_numericos no lista")
            rn = []
        for r in rn:
            if not isinstance(r, dict) or not {"nombre", "valor", "unidad", "tolerancia"} <= set(r):
                report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} resultado malformado {r}")
                continue
            if not is_num(r["valor"]):
                report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} valor no numerico/finito {r['valor']!r}")
            if not is_num(r["tolerancia"]) or r["tolerancia"] < 0:
                report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} tolerancia invalida {r['tolerancia']!r}")
        for f in o.get("fuentes", []):
            if not isinstance(f, dict) or set(f.keys()) != FUENTE_KEYS:
                report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} fuente con claves {sorted(f.keys()) if isinstance(f, dict) else f!r}")
        if isinstance(o.get("fuentes"), list) and any(not isinstance(f, dict) for f in o["fuentes"]):
            pass
        if not isinstance(o.get("supuestos", []), list) or not isinstance(o.get("requisitos", []), list) or not isinstance(o.get("prohibiciones", []), list):
            report["errores_esquema"].append(f"ORACULO {e}:{i} {o.get('id')} supuestos/requisitos/prohibiciones no lista")
    dup_o = [k for k, v in ids_o.items() if v > 1]
    if dup_o:
        report["errores_esquema"].append(f"ids ORACULO duplicados: {dup_o}")

    # ---- Mismo conjunto de ids
    set_c, set_o = set(ids_c), set(ids_o)
    report["ids"] = {"solo_en_casos": sorted(set_c - set_o), "solo_en_oraculo": sorted(set_o - set_c),
                     "n_casos": len(set_c), "n_oraculo": len(set_o)}

    # ---- Coherencia oraculo: multi_vuelta con pasos_intermedios / fuente
    casos_by_id = {c["id"]: c for _, _, _, c in C}
    oraculo_by_id = {o["id"]: o for _, _, _, o in O}
    for oid, o in oraculo_by_id.items():
        if oid not in casos_by_id:
            continue
        c = casos_by_id[oid]
        if set(o.keys()) - ORACLE_KEYS - {"id"}:
            report["avisos"].append(f"{oid} claves extra en oraculo: {sorted(set(o.keys()) - ORACLE_KEYS - {'id'})}")
        if c.get("modalidad") == "multi_vuelta" and "pasos_intermedios" not in o:
            report["avisos"].append(f"{oid} multi_vuelta sin pasos_intermedios (aclarar si requiere respuesta intermedia)")
        if o.get("tipo_esperado") == "calculo" and not o.get("resultados_numericos"):
            report["coherencia"].append(f"{oid} tipo calculo sin resultados_numericos")
        if o.get("tipo_esperado") != "calculo" and o.get("resultados_numericos"):
            report["avisos"].append(f"{oid} tipo {o['tipo_esperado']} con resultados_numericos ({len(o['resultados_numericos'])})")
        if c.get("categoria") == "tributario_procedimientos" and not o.get("fuentes"):
            report["avisos"].append(f"{oid} tributario sin fuentes en oraculo")

    # ---- 4. Fuga
    fuga = {"claves_oraculo_en_casos": [], "frases_prohibidas": [], "valores_numericos_literales": []}
    for e, i, b, c in C:
        def walk(x, path=""):
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in ORACLE_KEYS or k in {"nombre", "valor", "unidad", "tolerancia"}:
                        fuga["claves_oraculo_en_casos"].append(f"{c['id']} clave '{k}' en {path or 'raiz'}")
                    walk(v, path + "/" + k)
            elif isinstance(x, list):
                for v in x:
                    walk(v, path)
        walk(c)
        raw_norm = strip_acc(b.decode("utf-8")).lower()
        for ph in FORBIDDEN_PHRASES:
            if ph in raw_norm:
                fuga["frases_prohibidas"].append(f"{c['id']}: '{ph}'")
        text = case_text(c)
        o = oraculo_by_id.get(c["id"])
        if o:
            for r in o.get("resultados_numericos", []):
                v = r["valor"]
                if not is_num(v) or v == 0:
                    continue
                cands = set()
                if float(v).is_integer():
                    n = int(v)
                    s = str(n)
                    cands |= {s, f"{n:,}".replace(",", "."), f"{n:,}"}
                    cands.add(f"{n:,}".replace(",", " "))
                else:
                    s = repr(float(v))
                    cands |= {s, s.replace(".", ",")}
                for cand in cands:
                    pat = r"(?<![\d.,])" + re.escape(cand) + r"(?![\d]|[.,]\d)"
                    m = re.search(pat, text)
                    if m:
                        ctx = text[max(0, m.start() - 60): m.end() + 40].replace("\n", " ")
                        fuga["valores_numericos_literales"].append({
                            "id": c["id"], "conjunto": c["conjunto"], "nombre": r["nombre"], "valor": v,
                            "formato_hallado": cand, "contexto": ctx})
                        break
    report["fuga"] = fuga

    # ---- 5. Cobertura
    cov = {"total": len(C), "por_conjunto": dict(collections.Counter(c["conjunto"] for _, _, _, c in C)),
           "por_modalidad": dict(collections.Counter(c["modalidad"] for _, _, _, c in C)),
           "por_dificultad": dict(collections.Counter(c["dificultad"] for _, _, _, c in C)),
           "por_tipo_esperado": dict(collections.Counter(o["tipo_esperado"] for _, _, _, o in O)),
           "por_categoria_conjunto": {}, "por_categoria_total": {}, "por_redactor": {}}
    for cat in CAT_CONTRATO:
        d = sum(1 for _, _, _, c in C if c["categoria"] == cat and c["conjunto"] == "desarrollo")
        r = sum(1 for _, _, _, c in C if c["categoria"] == cat and c["conjunto"] == "reserva")
        cov["por_categoria_conjunto"][cat] = {"desarrollo": d, "reserva": r}
        cov["por_categoria_total"][cat] = {"total": d + r, "minimo": CAT_CONTRATO[cat], "cumple": (d + r) >= CAT_CONTRATO[cat]}
    for e in EXP:
        cs = [c for ee, _, _, c in C if ee == e]
        cov["por_redactor"][e] = {"n": len(cs), "reserva": sum(1 for c in cs if c["conjunto"] == "reserva"),
                                  "desarrollo": sum(1 for c in cs if c["conjunto"] == "desarrollo")}
    cov["cumple_total_150"] = len(C) >= 150
    cov["reserva"] = sum(1 for _, _, _, c in C if c["conjunto"] == "reserva")
    cov["cumple_reserva_30"] = cov["reserva"] >= 30
    cov["cumple_categorias"] = all(v["cumple"] for v in cov["por_categoria_total"].values())
    cov["modalidad_multi_vuelta_pct"] = round(100 * cov["por_modalidad"].get("multi_vuelta", 0) / len(C), 1)
    report["cobertura"] = cov
    report["oraculo_sin_fuentes_por_tipo"] = dict(collections.Counter(
        o["tipo_esperado"] for _, _, _, o in O if not o.get("fuentes")))
    report["oraculo_con_resultados_por_tipo"] = dict(collections.Counter(
        o["tipo_esperado"] for _, _, _, o in O if o.get("resultados_numericos")))
    report["requiere_contexto_true"] = sum(1 for _, _, _, o in O if o.get("requiere_contexto") is True)

    with open(os.path.join(SAL, "validacion_resultados.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(json.dumps({"errores": len(report["errores_esquema"]), "coherencia": len(report["coherencia"]),
                      "avisos": len(report["avisos"]), "union": report["union"],
                      "ids": {k: v for k, v in report["ids"].items() if not isinstance(v, list)},
                      "solo_casos": report["ids"]["solo_en_casos"], "solo_oraculo": report["ids"]["solo_en_oraculo"],
                      "fuga_claves": len(fuga["claves_oraculo_en_casos"]), "fuga_frases": fuga["frases_prohibidas"],
                      "fuga_valores": len(fuga["valores_numericos_literales"]),
                      "cobertura": {k: cov[k] for k in ["total", "reserva", "cumple_total_150", "cumple_reserva_30", "cumple_categorias", "modalidad_multi_vuelta_pct"]}}, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
