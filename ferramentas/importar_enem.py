#!/usr/bin/env python3
"""Importa questões de Matemática do ENEM (2009-2023) do repositório yunger7/enem-api
e gera dados/questoes.js + imagens/. Uso: python3 ferramentas/importar_enem.py"""
import json, re, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
RAW = "https://raw.githubusercontent.com/yunger7/enem-api/main/public"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def get(url): 
    for _ in range(3):
        try: return urllib.request.urlopen(url, timeout=30).read()
        except Exception as e: err = e
    raise err
ASSUNTOS = [  # heurística por palavras-chave (NÃO oficial)
 ("Probabilidade", r"probabilidade|sorteado|sorteio"),
 ("Análise combinatória", r"combina|permuta|anagrama|de quantas maneiras|quantas senhas"),
 ("Estatística", r"média|mediana|moda\b|desvio|gráfico de barras|histograma|frequência"),
 ("Matemática financeira", r"juros|prestação|financiamento|desconto|acréscimo|lucro|\bR\$"),
 ("Progressões", r"progress[aã]o|termo geral"),
 ("Trigonometria", r"seno|cosseno|tangente|ângulo de elevação|trigonom"),
 ("Geometria espacial", r"cilindro|cone\b|esfera|prisma|pirâmide|volume|capacidade|cubo"),
 ("Geometria analítica", r"plano cartesiano|coordenadas|reta de equação|circunferência de equação"),
 ("Funções", r"função|f\(x\)|parábola|gráfico da função|exponencial|logaritm"),
 ("Geometria plana", r"triângulo|área|perímetro|retângulo|quadrado|círculo|polígono|paralelo"),
 ("Aritmética", r"razão|proporção|porcentagem|%|fração|escala|regra de três|velocidade"),
]
def classifica(t):
    t = t.lower()
    for nome, rx in ASSUNTOS:
        if re.search(rx, t): return nome
    return None
def baixa(year, n, url):
    nome = url.split("/")[-1]; dest = f"{year}-{n}-{nome}"
    p = os.path.join(ROOT, "imagens", dest)
    if not os.path.exists(p): open(p, "wb").write(get(f"{RAW}/{year}/questions/{n}/{nome}"))
    return "imagens/" + dest
def questao(args):
    try: return _questao(args)
    except Exception as e:
        print('IGNORADA (imagem/dado indisponível):', args[:2], e); return None
def _questao(args):
    year, n, lang = args
    d = json.loads(get(f"{RAW}/{year}/questions/{n}/details.json"))
    if d.get("discipline") != "matematica" or not d.get("correctAlternative"): return None
    def troca(txt):
        return re.sub(r"!\[[^\]]*\]\((https://enem\.dev[^)]+)\)", lambda m: f"![]({baixa(year,n,m.group(1))})", txt or "")
    alts = {}
    for a in d["alternatives"]:
        alts[a["letter"]] = {"texto": troca(a["text"]), "imagem": baixa(year,n,a["file"]) if a.get("file") else None}
    enun = (troca(d.get("context")) + "\n\n" + (d.get("alternativesIntroduction") or "")).strip()
    return {"id": f"enem-{year}-q{n:03d}", "vestibular": "ENEM", "ano": year, "fase": "Prova única", "materia": "Matemática",
      "assunto": classifica(enun), "assunto_origem": "heurística (palavras-chave)", "dificuldade": None, "tipo": "objetiva",
      "numero_original": n, "enunciado": enun, "alternativas": alts, "gabarito": d["correctAlternative"], "resolucao": None,
      "fonte": f"https://enem.dev/{year}/questions/{n}", "prova_oficial": "https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos",
      "origem": "oficial", "validado": True, "licenca": "Questões: INEP/MEC. Dados via enem-api (GPL-2.0)"}
if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "imagens"), exist_ok=True)
    jobs = []
    for y in range(2009, 2024):
        det = json.loads(get(f"{RAW}/{y}/details.json"))
        seen = set()
        for q in det["questions"]:
            if q["discipline"] == "matematica" and q["index"] not in seen:
                seen.add(q["index"]); jobs.append((y, q["index"], None))
    with ThreadPoolExecutor(12) as ex: res = [r for r in ex.map(questao, jobs) if r]
    res.sort(key=lambda q: q["id"])
    open(os.path.join(ROOT, "dados", "questoes.js"), "w", encoding="utf-8").write(
        "window.QUESTOES = " + json.dumps(res, ensure_ascii=False) + ";\n")
    print(len(res), "questões salvas")
