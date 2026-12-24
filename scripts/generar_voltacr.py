"""
VoltaCR - dataset sintético de una red de carga para autos eléctricos en Costa Rica.
Periodo: 2025-06-01 a 2026-11-30 (18 meses). Semilla fija para reproducibilidad.
Todos los datos son ficticios. Poblaciones y coordenadas son aproximadas.
"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
OUT = Path(__file__).resolve().parents[1] / "data"
OUT.mkdir(exist_ok=True)

INICIO = pd.Timestamp("2025-06-01")
FIN = pd.Timestamp("2026-11-30")
DIAS = pd.date_range(INICIO, FIN, freq="D")
TEST_INI, TEST_FIN = pd.Timestamp("2026-10-05"), pd.Timestamp("2026-11-01")
CANTONES_PRUEBA = ["Heredia", "Desamparados", "Cartago"]
LIFT = 0.15

# ---------------------------------------------------------------- cantones
# canton, provincia, zona, lat, lon, poblacion aprox, indice_afluencia (0-1, adopción EV)
cant = [
    ("San José", "San José", "GAM", 9.9333, -84.0833, 350000, 0.45),
    ("Escazú", "San José", "GAM", 9.9180, -84.1400, 72000, 0.95),
    ("Santa Ana", "San José", "GAM", 9.9320, -84.1820, 62000, 0.90),
    ("Curridabat", "San José", "GAM", 9.9120, -84.0340, 72000, 0.80),
    ("Montes de Oca", "San José", "GAM", 9.9340, -84.0510, 50000, 0.80),
    ("Moravia", "San José", "GAM", 9.9610, -84.0490, 60000, 0.65),
    ("Tibás", "San José", "GAM", 9.9580, -84.0830, 70000, 0.45),
    ("Goicoechea", "San José", "GAM", 9.9470, -84.0540, 135000, 0.45),
    ("Desamparados", "San José", "GAM", 9.8970, -84.0630, 240000, 0.40),
    ("Alajuelita", "San José", "GAM", 9.9020, -84.1000, 95000, 0.25),
    ("Coronado", "San José", "GAM", 9.9760, -84.0080, 70000, 0.50),
    ("La Unión", "Cartago", "GAM", 9.9050, -83.9870, 105000, 0.70),
    ("Cartago", "Cartago", "GAM", 9.8640, -83.9190, 165000, 0.45),
    ("Paraíso", "Cartago", "GAM", 9.8380, -83.8660, 65000, 0.30),
    ("Heredia", "Heredia", "GAM", 9.9980, -84.1170, 140000, 0.60),
    ("Santo Domingo", "Heredia", "GAM", 9.9790, -84.0900, 48000, 0.65),
    ("Barva", "Heredia", "GAM", 10.0210, -84.1220, 45000, 0.50),
    ("Flores", "Heredia", "GAM", 10.0020, -84.1570, 25000, 0.60),
    ("San Pablo", "Heredia", "GAM", 9.9950, -84.0930, 30000, 0.55),
    ("Belén", "Heredia", "GAM", 9.9830, -84.1830, 25000, 0.85),
    ("Alajuela", "Alajuela", "GAM", 10.0160, -84.2140, 320000, 0.45),
    # fuera de la GAM (destinos y corredores)
    ("Garabito", "Puntarenas", "Pacífico Central", 9.6150, -84.6290, 26000, 0.30),
    ("Quepos", "Puntarenas", "Pacífico Central", 9.4310, -84.1620, 30000, 0.30),
    ("Puntarenas", "Puntarenas", "Pacífico Central", 9.9760, -84.8330, 130000, 0.25),
    ("Orotina", "Alajuela", "Pacífico Central", 9.9120, -84.5230, 25000, 0.25),
    ("Osa", "Puntarenas", "Pacífico Sur", 9.1570, -83.7410, 30000, 0.25),
    ("Liberia", "Guanacaste", "Guanacaste", 10.5930, -85.5450, 75000, 0.35),
    ("Santa Cruz", "Guanacaste", "Guanacaste", 10.2990, -85.8400, 65000, 0.40),
    ("Carrillo", "Guanacaste", "Guanacaste", 10.5510, -85.6970, 45000, 0.40),
    ("Nicoya", "Guanacaste", "Guanacaste", 9.8820, -85.5280, 55000, 0.30),
    ("Cañas", "Guanacaste", "Guanacaste", 10.4300, -85.0900, 30000, 0.20),
    ("San Carlos", "Alajuela", "Zona Norte", 10.4710, -84.6450, 190000, 0.30),
    ("San Ramón", "Alajuela", "GAM-Occidente", 10.0870, -84.4700, 90000, 0.30),
    ("Talamanca", "Limón", "Caribe", 9.6550, -82.7540, 40000, 0.25),
    ("Limón", "Limón", "Caribe", 9.9910, -83.0360, 100000, 0.20),
    ("Pococí", "Limón", "Caribe", 10.2140, -83.7850, 140000, 0.20),
]
cantones = pd.DataFrame(cant, columns=["canton", "provincia", "zona", "lat", "lon",
                                       "poblacion_aprox", "indice_afluencia"])
cantones["es_gam"] = cantones["zona"].eq("GAM")
cantones.insert(0, "canton_id", [f"C{i:02d}" for i in range(1, len(cantones) + 1)])

# ---------------------------------------------------------------- estaciones
# nombre, canton, tipo, lat, lon, apertura
E = [
    ("Escazú Centro Comercial", "Escazú", "centro_comercial", 9.9372, -84.1430, "2025-06-01"),
    ("Escazú Torre Corporativa", "Escazú", "oficinas", 9.9300, -84.1500, "2025-06-01"),
    ("Santa Ana Lindora", "Santa Ana", "centro_comercial", 9.9530, -84.1960, "2025-06-01"),
    ("Santa Ana Parque Empresarial", "Santa Ana", "oficinas", 9.9370, -84.1780, "2025-11-03"),
    ("Belén Zona Franca", "Belén", "oficinas", 9.9800, -84.1760, "2025-06-01"),
    ("Belén Hotel Conferencias", "Belén", "hotel", 9.9780, -84.1700, "2025-08-04"),
    ("Aeropuerto SJO Parqueo", "Alajuela", "aeropuerto", 9.9940, -84.2040, "2025-06-01"),
    ("Alajuela Centro Comercial", "Alajuela", "centro_comercial", 10.0040, -84.2040, "2025-06-01"),
    ("Heredia Centro Comercial", "Heredia", "centro_comercial", 9.9950, -84.1310, "2025-06-01"),
    ("Heredia Campus Tecnológico", "Heredia", "oficinas", 10.0010, -84.1100, "2026-01-12"),
    ("Flores Supermercado", "Flores", "supermercado", 10.0010, -84.1600, "2026-03-02"),
    ("Santo Domingo Supermercado", "Santo Domingo", "supermercado", 9.9780, -84.0880, "2025-10-06"),
    ("San José Centro Parqueo", "San José", "parqueo_publico", 9.9330, -84.0790, "2025-06-01"),
    ("San José Sabana Oficinas", "San José", "oficinas", 9.9370, -84.1010, "2025-06-01"),
    ("Montes de Oca San Pedro", "Montes de Oca", "centro_comercial", 9.9330, -84.0520, "2025-06-01"),
    ("Curridabat Pinares", "Curridabat", "centro_comercial", 9.9010, -84.0290, "2025-06-01"),
    ("Curridabat Supermercado", "Curridabat", "supermercado", 9.9150, -84.0400, "2026-02-02"),
    ("Moravia Centro Comercial", "Moravia", "centro_comercial", 9.9600, -84.0510, "2025-06-01"),
    ("Tibás Supermercado", "Tibás", "supermercado", 9.9560, -84.0800, "2026-05-04"),
    ("Goicoechea Guadalupe", "Goicoechea", "supermercado", 9.9470, -84.0560, "2025-09-01"),
    ("La Unión Tres Ríos", "La Unión", "centro_comercial", 9.9060, -83.9900, "2025-06-01"),
    ("Cartago Centro Comercial", "Cartago", "centro_comercial", 9.8700, -83.9350, "2025-07-07"),
    ("Desamparados Centro", "Desamparados", "supermercado", 9.8990, -84.0640, "2025-12-01"),
    ("Coronado Supermercado", "Coronado", "supermercado", 9.9750, -84.0100, "2026-04-06"),
    # corredores (carga rápida en ruta)
    ("Ruta 27 Orotina", "Orotina", "corredor", 9.9050, -84.5300, "2025-06-01"),
    ("Ruta 1 San Ramón", "San Ramón", "corredor", 10.0950, -84.4600, "2025-06-01"),
    ("Ruta 1 Cañas", "Cañas", "corredor", 10.4280, -85.0920, "2025-09-15"),
    ("Ruta 32 Guápiles", "Pococí", "corredor", 10.2160, -83.7900, "2025-10-20"),
    # destinos turísticos
    ("Jacó Playa", "Garabito", "playa", 9.6160, -84.6300, "2025-06-01"),
    ("Manuel Antonio Hotel", "Quepos", "hotel_turismo", 9.4100, -84.1600, "2025-06-01"),
    ("Uvita Ballena", "Osa", "playa", 9.1600, -83.7400, "2026-02-16"),
    ("Liberia Aeropuerto", "Liberia", "aeropuerto", 10.5930, -85.5450, "2025-06-01"),
    ("Tamarindo Playa", "Santa Cruz", "playa", 10.2990, -85.8380, "2025-06-01"),
    ("Papagayo Hotel", "Carrillo", "hotel_turismo", 10.6400, -85.6700, "2025-08-18"),
    ("Playas del Coco", "Carrillo", "playa", 10.5520, -85.6980, "2025-11-17"),
    ("Sámara Playa", "Nicoya", "playa", 9.8820, -85.5300, "2026-01-19"),
    ("La Fortuna Arenal", "San Carlos", "hotel_turismo", 10.4700, -84.6450, "2025-06-01"),
    ("Puerto Viejo Caribe", "Talamanca", "playa", 9.6560, -82.7540, "2025-12-15"),
    ("Limón Centro", "Limón", "parqueo_publico", 9.9900, -83.0350, "2026-06-01"),
    ("Puntarenas Paseo", "Puntarenas", "playa", 9.9760, -84.8300, "2025-06-01"),
]
est = pd.DataFrame(E, columns=["nombre", "canton", "tipo", "lat", "lon", "fecha_apertura"])
est["fecha_apertura"] = pd.to_datetime(est["fecha_apertura"])
est.insert(0, "estacion_id", [f"EST-{i:03d}" for i in range(1, len(est) + 1)])
est["nombre"] = "VoltaCR " + est["nombre"]
est = est.merge(cantones[["canton", "provincia", "zona"]], on="canton", how="left")
est = est[["estacion_id", "nombre", "tipo", "canton", "provincia", "zona", "lat", "lon", "fecha_apertura"]]

# ---------------------------------------------------------------- cargadores
conf = {  # (n_AC, n_DC)
    "centro_comercial": (3, 1), "oficinas": (4, 0), "supermercado": (2, 1),
    "parqueo_publico": (2, 1), "hotel": (3, 0), "aeropuerto": (2, 2),
    "corredor": (1, 3), "playa": (2, 1), "hotel_turismo": (3, 1),
}
rows = []
for _, s in est.iterrows():
    nac, ndc = conf[s.tipo]
    k = 1
    for _ in range(nac):
        kw = rng.choice([7.4, 11.0, 22.0], p=[0.3, 0.45, 0.25])
        rows.append((f"{s.estacion_id}-{k}", s.estacion_id, "AC", "Tipo 2", kw)); k += 1
    for _ in range(ndc):
        kw = rng.choice([60.0, 120.0, 180.0], p=[0.45, 0.4, 0.15]) if s.tipo != "supermercado" else 60.0
        rows.append((f"{s.estacion_id}-{k}", s.estacion_id, "DC", rng.choice(["CCS2", "CCS2", "CHAdeMO"]), kw)); k += 1
carg = pd.DataFrame(rows, columns=["cargador_id", "estacion_id", "corriente", "conector", "potencia_kw"])
carg["fabricante"] = rng.choice(["ABB", "Wallbox", "Delta", "Siemens"], len(carg))

# ---------------------------------------------------------------- calendario
feriados = pd.to_datetime([
    "2025-07-25", "2025-08-02", "2025-08-15", "2025-09-15", "2025-12-01", "2025-12-25",
    "2026-01-01", "2026-04-02", "2026-04-03", "2026-04-11", "2026-05-01", "2026-07-25",
    "2026-08-02", "2026-08-15", "2026-09-15"])
semana_santa = pd.date_range("2026-03-28", "2026-04-05")
fin_anio = pd.date_range("2025-12-20", "2026-01-04")
vac_medio = pd.date_range("2025-07-05", "2025-07-20").union(pd.date_range("2026-07-04", "2026-07-19"))

cal = pd.DataFrame({"fecha": DIAS})
cal["anio"] = cal.fecha.dt.year
cal["mes"] = cal.fecha.dt.month
cal["dia_semana"] = cal.fecha.dt.dayofweek  # 0=lunes
cal["es_feriado"] = cal.fecha.isin(feriados)
cal["periodo_especial"] = np.select(
    [cal.fecha.isin(semana_santa), cal.fecha.isin(fin_anio), cal.fecha.isin(vac_medio)],
    ["semana_santa", "fin_de_anio", "vacaciones_medio_anio"], "normal")
cal["temporada_turistica"] = np.where(cal.mes.isin([12, 1, 2, 3, 4]), "alta_seca",
                                np.where(cal.mes.isin([7]), "media", "verde_lluviosa"))

# ---------------------------------------------------------------- clima (por zona)
zonas = ["GAM", "GAM-Occidente", "Pacífico Central", "Pacífico Sur", "Guanacaste", "Zona Norte", "Caribe"]
tmax_base = {"GAM": 25.5, "GAM-Occidente": 26, "Pacífico Central": 31, "Pacífico Sur": 30.5,
             "Guanacaste": 33, "Zona Norte": 29.5, "Caribe": 29.5}
lluvia_mes = {  # mm promedio diario aproximado por mes
    "GAM":              [1, 1, 1, 3, 8, 9, 6, 7, 11, 12, 6, 2],
    "GAM-Occidente":    [2, 1, 1, 4, 9, 10, 7, 8, 12, 13, 7, 3],
    "Pacífico Central": [1, 1, 1, 4, 12, 13, 10, 12, 16, 18, 9, 2],
    "Pacífico Sur":     [3, 2, 3, 8, 15, 16, 14, 16, 19, 20, 13, 5],
    "Guanacaste":       [0, 0, 0, 1, 7, 8, 4, 6, 10, 11, 4, 1],
    "Zona Norte":       [8, 6, 5, 6, 10, 12, 13, 12, 10, 10, 11, 10],
    "Caribe":           [10, 7, 6, 7, 8, 9, 12, 10, 5, 6, 12, 13],
}
clim = []
for z in zonas:
    for d in DIAS:
        m = d.month - 1
        mu = lluvia_mes[z][m]
        llueve = rng.random() < min(0.95, 0.15 + mu / 14)
        mm = rng.gamma(1.2, mu / 0.6) if llueve else 0.0
        seco = -0.8 if mu > 8 else 0.6
        tmax = tmax_base[z] + seco + rng.normal(0, 1.0) - (0.06 * mm)
        clim.append((d, z, round(tmax, 1), round(tmax - rng.uniform(8, 11), 1), round(mm, 1)))
clima = pd.DataFrame(clim, columns=["fecha", "zona", "temp_max_c", "temp_min_c", "lluvia_mm"])
lluvia_lookup = clima.set_index(["zona", "fecha"])["lluvia_mm"]

# ---------------------------------------------------------------- autos
autos = pd.DataFrame([
    ("BYD Dolphin", 60.5, 11, 88, 0.20), ("BYD Seal", 82.5, 11, 150, 0.08),
    ("BYD Atto 3", 60.5, 7.4, 88, 0.12), ("Tesla Model 3", 60, 11, 170, 0.07),
    ("Tesla Model Y", 75, 11, 250, 0.08), ("Hyundai Kona Electric", 64, 11, 77, 0.09),
    ("Nissan Leaf", 40, 6.6, 50, 0.10), ("Kia EV6", 77.4, 11, 230, 0.05),
    ("MG4", 64, 11, 135, 0.07), ("JAC E-JS4", 55, 6.6, 60, 0.06),
    ("Volvo XC40 Recharge", 78, 11, 150, 0.04), ("Chevrolet Bolt", 65, 7.4, 55, 0.04),
], columns=["modelo", "bateria_kwh", "ac_max_kw", "dc_max_kw", "p"])
autos["p"] /= autos["p"].sum()

# ---------------------------------------------------------------- marketing (antes de usuarios)
n_d = len(DIAS)
t = np.arange(n_d) / n_d
campanas_def = [
    ("Meta", "META_Prospecting_DescargaApp", "instalaciones", 140, 4.4),
    ("Meta", "META_Retargeting_PrimeraCarga", "conversiones", 45, 6.0),
    ("Google Ads", "GADS_Search_CargadoresCR", "busqueda", 90, 5.1),
    ("Google Ads", "GADS_UAC_Instalaciones", "instalaciones", 110, 4.6),
    ("TikTok", "TTK_Awareness_EV_CR", "alcance", 60, 7.2),
]
mk = []
for plat, camp, obj, base_spend, cpi in campanas_def:
    inicio = 0 if camp != "TTK_Awareness_EV_CR" else 120
    for i, d in enumerate(DIAS):
        if i < inicio:
            continue
        estac = 1.25 if d.month in (12, 1) else (0.85 if d.month in (9, 10) else 1.0)
        spend = base_spend * (0.7 + 0.8 * t[i]) * estac * rng.lognormal(0, 0.15)
        cpm = {"Meta": 4.5, "Google Ads": 7.0, "TikTok": 3.2}[plat] * rng.lognormal(0, 0.1)
        impr = spend / cpm * 1000
        ctr = {"Meta": 0.011, "Google Ads": 0.035 if obj == "busqueda" else 0.009, "TikTok": 0.008}[plat]
        clics = rng.binomial(int(impr), ctr * rng.lognormal(0, 0.1))
        inst = max(0, int(rng.poisson(spend / cpi)))
        reg_real = rng.binomial(inst, 0.55) if inst > 0 else 0
        mk.append((d, plat, camp, obj, round(spend, 2), int(impr), int(clics), inst, reg_real))
mkt = pd.DataFrame(mk, columns=["fecha", "plataforma", "campana", "objetivo", "inversion_usd",
                                "impresiones", "clics", "instalaciones", "registros_reales"])
reg_pagados = mkt.groupby(["fecha", "plataforma"])["registros_reales"].sum().unstack(fill_value=0)

# ---------------------------------------------------------------- usuarios
gam = cantones[cantones.es_gam].copy()
w_res = cantones["poblacion_aprox"] * cantones["indice_afluencia"] ** 1.6
w_res = np.where(cantones.es_gam, w_res, w_res * 0.35)
w_res = w_res / w_res.sum()
cant_names = cantones.canton.values
users = []
for i, d in enumerate(DIAS):
    org = 10 + 30 * t[i] ** 1.1
    if d.dayofweek >= 5:
        org *= 1.15
    n_org = rng.poisson(org)
    pagados = reg_pagados.loc[d] if d in reg_pagados.index else pd.Series(dtype=int)
    canales = ["organico"] * n_org + ["referido"] * rng.poisson(org * 0.15)
    for plat, n in pagados.items():
        canales += [plat] * int(n)
    if not canales:
        continue
    res = rng.choice(cant_names, size=len(canales), p=w_res)
    # efecto de la campaña geo (radio + vallas) en cantones de prueba: no atribuible, entra como orgánico
    if TEST_INI <= d <= TEST_FIN:
        extra = []
        for c in CANTONES_PRUEBA:
            base_c = (res == c).sum()
            extra += [c] * rng.poisson(base_c * LIFT)
        res = np.concatenate([res, np.array(extra, dtype=object)])
        canales += ["organico"] * len(extra)
    for c, ch in zip(res, canales):
        users.append((d, c, ch))
usr = pd.DataFrame(users, columns=["fecha_registro", "canton_residencia", "canal_adquisicion"])
usr = usr.sample(frac=1, random_state=1).sort_values("fecha_registro", kind="stable").reset_index(drop=True)
usr.insert(0, "usuario_id", [f"U{i:06d}" for i in range(1, len(usr) + 1)])
usr["modelo_auto"] = rng.choice(autos.modelo, len(usr), p=autos.p)
usr["sistema_operativo"] = rng.choice(["Android", "iOS"], len(usr), p=[0.58, 0.42])
usr["fecha_registro"] = usr["fecha_registro"] + pd.to_timedelta(rng.integers(6 * 60, 23 * 60, len(usr)), unit="m")
auto_info = autos.set_index("modelo")

# ---------------------------------------------------------------- planes y suscripciones
planes = pd.DataFrame([
    ("Básico", 0, 0.00, "Paga por kWh, sin mensualidad"),
    ("Plus", 9900, 0.15, "15% de descuento por kWh"),
    ("Pro", 19900, 0.25, "25% de descuento por kWh + reserva de cargador"),
], columns=["plan", "mensualidad_crc", "descuento_kwh", "descripcion"])
sub_mask = rng.random(len(usr)) < 0.27
subs = usr.loc[sub_mask, ["usuario_id", "fecha_registro"]].copy()
subs["plan"] = rng.choice(["Plus", "Pro"], len(subs), p=[0.7, 0.3])
subs["fecha_inicio"] = (subs.fecha_registro + pd.to_timedelta(rng.exponential(25, len(subs)), unit="D")).dt.normalize()
meses = rng.geometric(0.045, len(subs))
subs["fecha_fin"] = subs.fecha_inicio + pd.to_timedelta(meses * 30, unit="D")
subs = subs[subs.fecha_inicio <= FIN]
subs.loc[subs.fecha_fin > FIN, "fecha_fin"] = pd.NaT
subs["estado"] = np.where(subs.fecha_fin.isna(), "activa", "cancelada")
subs["mensualidad_crc"] = subs.plan.map(planes.set_index("plan").mensualidad_crc)
subs = subs.drop(columns="fecha_registro").reset_index(drop=True)
subs.insert(0, "suscripcion_id", [f"S{i:05d}" for i in range(1, len(subs) + 1)])
sub_lookup = subs.set_index("usuario_id")[["plan", "fecha_inicio", "fecha_fin"]]
desc = planes.set_index("plan").descuento_kwh.to_dict()

# ---------------------------------------------------------------- tickets de mantenimiento
costero = est.set_index("estacion_id").zona.ne("GAM").to_dict()
apertura = est.set_index("estacion_id").fecha_apertura.to_dict()
tk = []
fallas = ["conector_dañado", "error_comunicacion", "sobrecalentamiento", "falla_lector_pago", "vandalismo", "humedad_corrosion"]
codigos = {"conector_dañado": "E01", "error_comunicacion": "E02", "sobrecalentamiento": "E03",
           "falla_lector_pago": "E04", "vandalismo": "E05", "humedad_corrosion": "E06"}
for _, c in carg.iterrows():
    op_ini = apertura[c.estacion_id]
    meses_op = (FIN - op_ini).days / 30
    rate = (0.55 if c.corriente == "DC" else 0.22) * (1.6 if costero[c.estacion_id] else 1.0)
    n = rng.poisson(rate * meses_op)
    for _ in range(n):
        ini = op_ini + pd.Timedelta(minutes=int(rng.integers(0, int(meses_op * 30 * 1440))))
        p = np.array([0.22, 0.25, 0.15 if c.corriente == "DC" else 0.05, 0.18, 0.08, 0.25 if costero[c.estacion_id] else 0.07])
        f = rng.choice(fallas, p=p / p.sum())
        horas = rng.lognormal(np.log(20 if not costero[c.estacion_id] else 40), 0.8)
        fin = ini + pd.Timedelta(hours=float(horas))
        costo = int(rng.lognormal(np.log(85000 if f != "conector_dañado" else 240000), 0.5) // 100 * 100)
        tk.append((c.cargador_id, c.estacion_id, f, codigos[f], ini, fin, round(horas, 1), costo))
tickets = pd.DataFrame(tk, columns=["cargador_id", "estacion_id", "tipo_falla", "codigo_error",
                                    "fecha_apertura", "fecha_cierre", "horas_fuera_servicio", "costo_reparacion_crc"])
tickets = tickets[tickets.fecha_apertura <= FIN].sort_values("fecha_apertura").reset_index(drop=True)
tickets.loc[tickets.fecha_cierre > FIN + pd.Timedelta(days=1), "fecha_cierre"] = pd.NaT
tickets["estado"] = np.where(tickets.fecha_cierre.isna(), "abierto", "cerrado")
tickets.insert(0, "ticket_id", [f"T{i:05d}" for i in range(1, len(tickets) + 1)])
ticket_iv = {}
for r in tickets.itertuples():
    ticket_iv.setdefault(r.cargador_id, []).append((r.fecha_apertura, r.fecha_cierre if pd.notna(r.fecha_cierre) else FIN + pd.Timedelta(days=2)))

# ---------------------------------------------------------------- sesiones de carga
H = {
    "centro_comercial": [0, 0, 0, 0, 0, 0, 0.2, 0.4, 0.7, 1.2, 2.0, 2.6, 3.0, 2.8, 2.4, 2.3, 2.6, 3.0, 3.2, 3.0, 2.2, 1.2, 0.4, 0.1],
    "oficinas":         [0, 0, 0, 0, 0, 0.1, 0.6, 3.0, 4.0, 2.6, 1.2, 1.0, 1.6, 1.4, 0.9, 0.6, 0.4, 0.3, 0.2, 0.1, 0, 0, 0, 0],
    "supermercado":     [0, 0, 0, 0, 0, 0, 0.3, 0.8, 1.2, 1.5, 1.8, 2.0, 1.8, 1.4, 1.3, 1.5, 2.0, 2.6, 2.8, 2.4, 1.6, 0.8, 0.2, 0],
    "parqueo_publico":  [0, 0, 0, 0, 0, 0.2, 0.8, 2.0, 2.6, 2.2, 1.8, 1.8, 2.0, 1.8, 1.6, 1.4, 1.4, 1.2, 0.8, 0.5, 0.3, 0.1, 0, 0],
    "hotel":            [0.2, 0, 0, 0, 0, 0, 0.2, 0.4, 0.6, 0.6, 0.6, 0.7, 0.8, 0.9, 1.2, 1.8, 2.2, 2.6, 2.8, 2.6, 2.2, 1.6, 1.0, 0.5],
    "aeropuerto":       [0.3, 0.2, 0.3, 0.6, 1.4, 2.0, 2.0, 1.8, 1.6, 1.6, 1.6, 1.6, 1.7, 1.7, 1.6, 1.6, 1.7, 1.8, 1.6, 1.4, 1.2, 1.0, 0.8, 0.5],
    "corredor":         [0, 0, 0, 0, 0.1, 0.4, 1.0, 2.0, 2.8, 3.0, 2.8, 2.4, 2.2, 2.4, 2.8, 3.0, 2.8, 2.2, 1.6, 1.0, 0.6, 0.3, 0.1, 0],
    "playa":            [0, 0, 0, 0, 0, 0, 0.3, 0.8, 1.6, 2.4, 2.8, 2.8, 2.6, 2.4, 2.4, 2.2, 2.0, 1.6, 1.2, 0.8, 0.6, 0.4, 0.2, 0],
    "hotel_turismo":    [0.2, 0, 0, 0, 0, 0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.8, 2.4, 2.8, 2.8, 2.4, 2.0, 1.6, 1.2, 0.8, 0.5, 0.3],
}
H = {k: np.array(v) / np.sum(v) for k, v in H.items()}
BASE = {"centro_comercial": 10, "oficinas": 7, "supermercado": 6, "parqueo_publico": 6, "hotel": 3.5,
        "aeropuerto": 8, "corredor": 9, "playa": 5.5, "hotel_turismo": 4.5}
TURISMO = {"playa", "hotel_turismo", "corredor"}

def dow_f(tipo, dow):
    if tipo == "oficinas":
        return [1.1, 1.1, 1.1, 1.1, 1.0, 0.3, 0.15][dow]
    if tipo in ("centro_comercial", "supermercado"):
        return [0.85, 0.85, 0.9, 0.9, 1.1, 1.45, 1.35][dow]
    if tipo == "corredor":
        return [0.8, 0.7, 0.7, 0.8, 1.35, 1.25, 1.5][dow]
    if tipo in ("playa", "hotel_turismo"):
        return [0.75, 0.7, 0.7, 0.8, 1.1, 1.6, 1.4][dow]
    return 1.0

cal_i = cal.set_index("fecha")
def season_f(tipo, zona, d):
    r = cal_i.loc[d]
    f = 1.0
    if tipo in TURISMO or tipo == "aeropuerto":
        if r.temporada_turistica == "alta_seca":
            f *= 1.5 if zona == "Guanacaste" else 1.3
        elif r.temporada_turistica == "media":
            f *= 1.15
        elif d.month in (9, 10):
            f *= 0.72 if zona != "Caribe" else 1.15  # el Caribe es más seco en set-oct
        if r.periodo_especial == "semana_santa":
            f *= 2.1
        elif r.periodo_especial == "fin_de_anio":
            f *= 1.8
        elif r.periodo_especial == "vacaciones_medio_anio":
            f *= 1.3
        if r.es_feriado:
            f *= 1.3
    else:
        if r.periodo_especial == "semana_santa":
            f *= 0.55
        elif r.periodo_especial == "fin_de_anio":
            f *= 0.75 if tipo == "oficinas" else 1.15
        if r.es_feriado:
            f *= 0.5 if tipo == "oficinas" else 1.1
        if d.month == 12 and tipo == "centro_comercial":
            f *= 1.2
    return f

usr_reg = usr.fecha_registro.values.astype("datetime64[ns]")
usr_cant = usr.canton_residencia.values
by_cant = {c: np.where(usr_cant == c)[0] for c in cant_names}
carg_by_est = {e: g.reset_index(drop=True) for e, g in carg.groupby("estacion_id")}
est_i = est.set_index("estacion_id")

def pick_user(day, canton=None):
    lim = np.datetime64(day + pd.Timedelta(days=1))
    if canton is not None and rng.random() < 0.55 and len(by_cant.get(canton, [])):
        idxs = by_cant[canton]
        k = np.searchsorted(usr_reg[idxs], lim)
        if k > 0:
            return idxs[int(k * rng.random() ** 1.25)]
    k = np.searchsorted(usr_reg, lim)
    return int(k * rng.random() ** 1.25) if k > 0 else None

def make_session(e_id, start, u_idx, first=False):
    s = est_i.loc[e_id]
    cs = carg_by_est[e_id]
    if s.tipo == "corredor":
        pdc = 0.85
    elif s.tipo in ("oficinas", "hotel"):
        pdc = 0.0
    else:
        pdc = 0.35
    dc = cs[cs.corriente == "DC"]
    ac = cs[cs.corriente == "AC"]
    use_dc = len(dc) > 0 and (len(ac) == 0 or rng.random() < pdc)
    c = (dc if use_dc else ac).sample(1, random_state=int(rng.integers(1e9))).iloc[0]
    car = auto_info.loc[usr.modelo_auto.iat[u_idx]]
    if use_dc:
        mins = rng.uniform(15, 55)
        kw = min(c.potencia_kw, car.dc_max_kw) * rng.uniform(0.65, 0.85)
    else:
        if s.tipo in ("hotel", "hotel_turismo") and start.hour >= 17:
            mins = rng.uniform(300, 660)
        elif s.tipo == "oficinas":
            mins = rng.uniform(150, 480)
        else:
            mins = rng.uniform(45, 180)
        kw = min(c.potencia_kw, car.ac_max_kw) * rng.uniform(0.85, 0.95)
    kwh = min(kw * mins / 60, car.bateria_kwh * rng.uniform(0.35, 0.85))
    end = start + pd.Timedelta(minutes=float(mins))
    # plan vigente
    uid = usr.usuario_id.iat[u_idx]
    plan = "Básico"
    if uid in sub_lookup.index:
        sp = sub_lookup.loc[uid]
        if sp.fecha_inicio <= start and (pd.isna(sp.fecha_fin) or start < sp.fecha_fin):
            plan = sp.plan
    precio = 265 if use_dc else 185
    monto = round(kwh * precio * (1 - desc[plan]))
    metodo = "suscripcion" if plan != "Básico" else rng.choice(["tarjeta_app", "sinpe_movil"], p=[0.68, 0.32])
    return (c.cargador_id, e_id, uid, start, end, round(mins, 1), round(kwh, 2), precio, plan, monto, metodo, first)

ses = []
# primeras cargas: ~78% de los usuarios cargan en los días siguientes al registro, cerca de su cantón
est_coords = est[["estacion_id", "lat", "lon", "tipo", "fecha_apertura"]].values
cc = cantones.set_index("canton")[["lat", "lon"]]
def nearest_open(canton, day):
    la, lo = cc.loc[canton]
    best, bd = None, 1e9
    for e_id, elat, elon, tipo, ap in est_coords:
        if ap > day or tipo in TURISMO or tipo in ("oficinas", "hotel", "aeropuerto"):
            continue
        d2 = (elat - la) ** 2 + (elon - lo) ** 2
        if d2 < bd:
            best, bd = e_id, d2
    return best

for i in range(len(usr)):
    reg0 = usr.fecha_registro.iat[i]
    p_first = 0.78
    if usr_cant[i] in CANTONES_PRUEBA and TEST_INI <= reg0 <= TEST_FIN + pd.Timedelta(days=1):
        p_first = 0.88  # la oferta "primer kWh gratis" acelera la primera carga
    if rng.random() > p_first:
        continue
    reg = usr.fecha_registro.iat[i]
    prob_ok = 0.78
    day = (reg + pd.Timedelta(days=float(rng.exponential(4)))).normalize()
    if day > FIN:
        continue
    canton = usr_cant[i]
    e_id = nearest_open(canton, day) if rng.random() < 0.8 else est.estacion_id.iat[int(rng.integers(len(est)))]
    if apertura[e_id] > day:
        e_id = nearest_open(canton, day)
    tipo = est_i.loc[e_id].tipo
    hr = rng.choice(24, p=H[tipo])
    start = day + pd.Timedelta(hours=int(hr), minutes=int(rng.integers(0, 60)))
    if start < reg:
        start = reg + pd.Timedelta(minutes=int(rng.integers(20, 240)))
    ses.append(make_session(e_id, start, i, first=True))

# sesiones recurrentes
ramp = {e: 1.0 for e in est.estacion_id}
for _, s in est.iterrows():
    for d in DIAS:
        if d < s.fecha_apertura:
            continue
        madurez = min(1.0, 0.35 + (d - s.fecha_apertura).days / 120)
        growth = 0.55 + 0.75 * ((d - INICIO).days / n_d)
        rain = lluvia_lookup.loc[(s.zona, d)]
        rf = (0.7 if s.tipo in ("playa",) else 0.93) if rain > 20 else 1.0
        lam = BASE[s.tipo] * dow_f(s.tipo, d.dayofweek) * season_f(s.tipo, s.zona, d) * growth * madurez * rf
        n = rng.poisson(lam)
        for _ in range(n):
            hr = rng.choice(24, p=H[s.tipo])
            start = d + pd.Timedelta(hours=int(hr), minutes=int(rng.integers(0, 60)))
            u = pick_user(d, s.canton if s.zona == "GAM" else None)
            if u is None or usr_reg[u] > np.datetime64(start):
                continue
            ses.append(make_session(s.estacion_id, start, u))

sesiones = pd.DataFrame(ses, columns=["cargador_id", "estacion_id", "usuario_id", "inicio", "fin", "duracion_min",
                                      "kwh", "precio_crc_kwh", "plan_vigente", "monto_crc", "metodo_pago", "es_primera_carga"])
# quitar sesiones que caen en un cargador fuera de servicio
def en_falla(r):
    for a, b in ticket_iv.get(r.cargador_id, []):
        if a <= r.inicio <= b:
            return True
    return False
mask = np.array([en_falla(r) for r in sesiones[["cargador_id", "inicio"]].itertuples()])
sesiones = sesiones[~mask]
sesiones = sesiones[sesiones.inicio <= FIN + pd.Timedelta(hours=23, minutes=59)]
sesiones = sesiones.sort_values("inicio").reset_index(drop=True)
# es_primera_carga coherente: primera sesión real de cada usuario
sesiones["es_primera_carga"] = ~sesiones.duplicated("usuario_id")
sesiones.insert(0, "sesion_id", [f"SES{i:07d}" for i in range(1, len(sesiones) + 1)])

# ---------------------------------------------------------------- tarifas
tarifas = pd.DataFrame([
    ("punta", "10:01-12:30 y 17:31-20:00", 128.0),
    ("valle", "06:01-10:00 y 12:31-17:30", 78.0),
    ("nocturna", "20:01-06:00", 46.0),
], columns=["franja", "horario", "costo_energia_crc_kwh"])
def franja(ts):
    m = ts.dt.hour * 60 + ts.dt.minute
    return np.select([((m > 600) & (m <= 750)) | ((m > 1050) & (m <= 1200)),
                      ((m > 360) & (m <= 600)) | ((m > 750) & (m <= 1050))], ["punta", "valle"], "nocturna")
sesiones["franja_tarifaria"] = franja(sesiones.inicio)
sesiones["costo_energia_crc"] = (sesiones.kwh * sesiones.franja_tarifaria.map(tarifas.set_index("franja").costo_energia_crc_kwh)).round()

# ---------------------------------------------------------------- marketing reportado por plataforma (con discrepancias para QA)
rep = mkt.copy()
infl = {"Meta": 1.18, "Google Ads": 1.07, "TikTok": 1.30}
rep["registros_reportados"] = [int(rng.binomial(max(r, 0), min(0.99, 0.97)) * infl[p] + rng.poisson(0.5))
                               for r, p in zip(rep.registros_reales, rep.plataforma)]
# zona horaria: las plataformas reportan en UTC; ~25% de los registros del día pasan al siguiente
rep = rep.sort_values(["campana", "fecha"])
shift = (rep.groupby("campana").registros_reportados.shift(1).fillna(0) * 0.25).round()
rep["registros_reportados"] = (rep.registros_reportados * 0.75).round() + shift
# datos tardíos: TikTok últimos 3 días incompletos
late = (rep.plataforma == "TikTok") & (rep.fecha > FIN - pd.Timedelta(days=3))
rep.loc[late, ["instalaciones", "registros_reportados"]] = (rep.loc[late, ["instalaciones", "registros_reportados"]] * 0.45).round()
# 2 días sin datos de Meta por falla de la conexión
falt = (rep.plataforma == "Meta") & rep.fecha.isin(pd.to_datetime(["2026-08-14", "2026-08-15"]))
rep = rep[~falt]
# duplicado accidental de un día de Google
dup = rep[(rep.plataforma == "Google Ads") & (rep.fecha == pd.Timestamp("2026-10-20"))]
rep = pd.concat([rep, dup])
campanas_marketing = rep.drop(columns="registros_reales").sort_values(["fecha", "plataforma", "campana"]).reset_index(drop=True)
campanas_marketing["registros_reportados"] = campanas_marketing.registros_reportados.astype(int)
campanas_marketing["zona_horaria_reporte"] = "UTC"

# ---------------------------------------------------------------- telemetría IoT (últimas 13 semanas, cada 15 min)
T_INI = pd.Timestamp("2026-09-01")
grid = pd.date_range(T_INI, FIN + pd.Timedelta(hours=23, minutes=45), freq="15min")
ng = len(grid)
zona_est = est.set_index("estacion_id").zona.to_dict()
ses_t = sesiones[sesiones.fin >= T_INI]
tel_parts = []
temp_amb = clima.set_index(["zona", "fecha"])[["temp_max_c", "temp_min_c"]]
for c in carg.itertuples():
    if apertura[c.estacion_id] > FIN:
        continue
    estado = np.full(ng, "disponible", dtype=object)
    err = np.full(ng, "", dtype=object)
    s_c = ses_t[ses_t.cargador_id == c.cargador_id]
    for a, b in zip(s_c.inicio.values, s_c.fin.values):
        i0 = max(0, np.searchsorted(grid.values, a))
        i1 = min(ng, np.searchsorted(grid.values, b))
        estado[i0:i1] = "cargando"
    for r in tickets[(tickets.cargador_id == c.cargador_id)].itertuples():
        b = r.fecha_cierre if pd.notna(r.fecha_cierre) else FIN + pd.Timedelta(days=1)
        if b < T_INI:
            continue
        i0 = max(0, np.searchsorted(grid.values, np.datetime64(r.fecha_apertura)))
        i1 = min(ng, np.searchsorted(grid.values, np.datetime64(b)))
        estado[i0:i1] = "falla"
        err[i0:i1] = r.codigo_error
    # cortes de conectividad breves
    for _ in range(rng.poisson(4)):
        i0 = int(rng.integers(0, ng - 12))
        estado[i0:i0 + int(rng.integers(1, 12))] = "offline"
    z = zona_est[c.estacion_id]
    days = grid.normalize()
    tm = temp_amb.loc[z].reindex(days)
    hrs = grid.hour.values + grid.minute.values / 60
    amb = tm.temp_min_c.values + (tm.temp_max_c.values - tm.temp_min_c.values) * np.clip(np.sin((hrs - 6) / 12 * np.pi), 0, 1)
    heat = np.where(estado == "cargando", 14 if c.corriente == "DC" else 6, 2)
    temp = amb + heat + rng.normal(0, 0.8, ng)
    if c.corriente == "DC":
        sobre = (estado == "falla") & (err == "E03")
        temp[sobre] += 25
    potencia = np.where(estado == "cargando", c.potencia_kw * rng.uniform(0.55, 0.9, ng), 0.0)
    df = pd.DataFrame({"timestamp": grid, "cargador_id": c.cargador_id, "estado": estado,
                       "potencia_kw": potencia.round(1), "temperatura_c": temp.round(1), "codigo_error": err})
    df = df[df.estado != "offline"] if False else df
    df.loc[df.estado == "offline", ["potencia_kw", "temperatura_c"]] = np.nan
    tel_parts.append(df)
telemetria = pd.concat(tel_parts, ignore_index=True)

# ---------------------------------------------------------------- eventos de la app (últimos 6 meses)
E_INI = pd.Timestamp("2026-06-01")
ev = []
s6 = sesiones[sesiones.inicio >= E_INI]
for r in s6.itertuples():
    ev.append((r.usuario_id, "busqueda_estacion", r.inicio - pd.Timedelta(minutes=float(rng.uniform(8, 30))), r.estacion_id))
    ev.append((r.usuario_id, "ver_estacion", r.inicio - pd.Timedelta(minutes=float(rng.uniform(2, 8))), r.estacion_id))
    if r.plan_vigente == "Pro" and rng.random() < 0.5:
        ev.append((r.usuario_id, "reserva_cargador", r.inicio - pd.Timedelta(minutes=float(rng.uniform(20, 90))), r.estacion_id))
    ev.append((r.usuario_id, "inicio_carga", r.inicio, r.estacion_id))
    ev.append((r.usuario_id, "pago", r.fin + pd.Timedelta(seconds=float(rng.uniform(5, 90))), r.estacion_id))
# búsquedas sin carga (abandono)
n_ab = int(len(s6) * 0.35)
idx = rng.integers(0, len(s6), n_ab)
for j in idx:
    r = s6.iloc[j]
    ts = r.inicio + pd.Timedelta(days=float(rng.uniform(-3, 3)))
    ev.append((r.usuario_id, "busqueda_estacion", ts, est.estacion_id.iat[int(rng.integers(len(est)))]))
    if rng.random() < 0.4:
        ev.append((r.usuario_id, "ver_estacion", ts + pd.Timedelta(minutes=2), est.estacion_id.iat[int(rng.integers(len(est)))]))
nu = usr[usr.fecha_registro >= E_INI]
for r in nu.itertuples():
    ev.append((r.usuario_id, "instalacion_app", r.fecha_registro - pd.Timedelta(minutes=float(rng.uniform(3, 600))), None))
    ev.append((r.usuario_id, "registro", r.fecha_registro, None))
eventos = pd.DataFrame(ev, columns=["usuario_id", "evento", "timestamp", "estacion_id"])
eventos = eventos[(eventos.timestamp >= E_INI) & (eventos.timestamp <= FIN + pd.Timedelta(days=1))]
eventos = eventos.sort_values("timestamp").reset_index(drop=True)
eventos.insert(0, "evento_id", [f"EV{i:07d}" for i in range(1, len(eventos) + 1)])

# ---------------------------------------------------------------- geo test
gam_c = cantones[cantones.es_gam].canton.tolist()
u = usr.assign(fecha=usr.fecha_registro.dt.normalize())
reg_c = u.groupby(["fecha", "canton_residencia"]).size().rename("registros")
fc = sesiones[sesiones.es_primera_carga].merge(usr[["usuario_id", "canton_residencia"]], on="usuario_id")
fc = fc.assign(fecha=fc.inicio.dt.normalize()).groupby(["fecha", "canton_residencia"]).size().rename("primeras_cargas")
s_c = sesiones.merge(est[["estacion_id", "canton"]], on="estacion_id").assign(fecha=lambda x: x.inicio.dt.normalize())
s_agg = s_c.groupby(["fecha", "canton"]).agg(sesiones_en_canton=("sesion_id", "size"), ingresos_crc=("monto_crc", "sum"))
idx = pd.MultiIndex.from_product([DIAS, gam_c], names=["fecha", "canton"])
kpi = pd.DataFrame(index=idx)
kpi = kpi.join(reg_c.rename_axis(["fecha", "canton"])).join(fc.rename_axis(["fecha", "canton"])).join(s_agg)
kpi = kpi.fillna(0).astype({"registros": int, "primeras_cargas": int, "sesiones_en_canton": int, "ingresos_crc": int}).reset_index()
kpi_diario_canton = kpi

campana_geo = pd.DataFrame({"canton": gam_c})
campana_geo["grupo"] = np.where(campana_geo.canton.isin(CANTONES_PRUEBA), "prueba", "control")
campana_geo["medio"] = np.where(campana_geo.grupo == "prueba", "radio_local + vallas", None)
campana_geo["fecha_inicio"] = TEST_INI
campana_geo["fecha_fin"] = TEST_FIN
campana_geo["inversion_usd"] = np.where(campana_geo.canton == "Heredia", 6500,
                                np.where(campana_geo.canton == "Desamparados", 7000,
                                np.where(campana_geo.canton == "Cartago", 6000, 0)))

# ---------------------------------------------------------------- guardar
tablas = {
    "cantones": cantones, "estaciones": est, "cargadores": carg, "calendario": cal, "clima": clima,
    "autos": autos.drop(columns="p"), "planes": planes, "usuarios": usr, "suscripciones": subs,
    "sesiones_carga": sesiones, "tickets_mantenimiento": tickets, "tarifas_energia": tarifas,
    "campanas_marketing": campanas_marketing, "telemetria_iot": telemetria, "eventos_app": eventos,
    "kpi_diario_canton": kpi_diario_canton, "campana_geo": campana_geo,
}
(OUT / "csv").mkdir(exist_ok=True)
(OUT / "parquet").mkdir(exist_ok=True)
for name, df in tablas.items():
    df.to_csv(OUT / "csv" / f"{name}.csv", index=False, encoding="utf-8")
    df.to_parquet(OUT / "parquet" / f"{name}.parquet", index=False)
    print(f"{name:24s} {len(df):>9,} filas")
# tabla interna con la verdad del marketing (para validar el QA)
PRIVADO = OUT.parent / "privado"
PRIVADO.mkdir(parents=True, exist_ok=True)
mkt[["fecha", "plataforma", "campana", "registros_reales"]].to_csv(PRIVADO / "clave_registros_reales_marketing.csv", index=False)
