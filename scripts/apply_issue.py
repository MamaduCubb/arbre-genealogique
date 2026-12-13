"""Applique une proposition « Ajouter une personne » (formulaire GitHub) à data/arbre.json."""
import json, os, re, sys, unicodedata
def slug(s):
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")
def fold(s): return slug(s).replace("-", "")
body, num = os.environ["ISSUE_BODY"], os.environ.get("ISSUE_NUMBER", "?")
f = {}
for m in re.finditer(r"^### (.+?)\n\n(.*?)(?=\n### |\Z)", body.replace("\r", "") + "\n", re.S | re.M):
    v = m.group(2).strip(); f[m.group(1).strip()] = "" if v == "_No response_" else v
def get(k): return f.get(k, "").strip()
CIBLE, TYPE, NOM = "Personne déjà dans l'arbre", "La nouvelle personne est", "Nom complet de la nouvelle personne"
FONC = "Fonction connue (facultatif)"
AUTRE, SEXE, NOTE, QUI = "Autre parent ou conjoint(e) (facultatif)", "Sexe", "Remarques (facultatif)", "Votre nom et votre lien de parenté"
path = "data/arbre.json"
d = json.load(open(path, encoding="utf-8")); P = {p["id"]: p for p in d["personnes"]}
def find(txt):
    m = re.search(r"\[([a-z0-9-]+)\]\s*$", txt)
    if m and m.group(1) in P: return P[m.group(1)]
    name = re.sub(r"\s*\[[^\]]*\]\s*$", "", txt)
    hits = [p for p in P.values() if fold(p["nom"]) == fold(name)]
    if len(hits) != 1:
        sys.exit(f"« {name} » : {len(hits)} personne(s) trouvée(s) dans l'arbre. Précisez avec l'identifiant [id] indiqué sur le site.")
    return hits[0]
nom, typ = get(NOM), get(TYPE)
if not nom or not get(CIBLE): sys.exit("Le nom de la personne et la personne de référence sont obligatoires.")
if len(nom) > 80: sys.exit("Nom trop long.")
cible = find(get(CIBLE))
base, i, k = slug(nom), "", 1
while base + i in P: k += 1; i = f"-{k}"
sexe = {"Homme": "m", "Femme": "f"}.get(get(SEXE), "")
note = " · ".join(x for x in [get(NOTE), f"proposé par {get(QUI)} (#{num})" if get(QUI) else f"proposition #{num}"] if x)[:300]
p = dict(id=base + i, nom=nom, sexe=sexe, parents=[], fonction=get(FONC), note=note, incertain=False)
if typ.startswith("Un enfant"):
    p["parents"] = [cible["id"]] + ([find(get(AUTRE))["id"]] if get(AUTRE) else [])
elif typ.startswith("Un conjoint"):
    p["conjoint_de"] = cible["id"]
elif typ.startswith("Un parent"):
    if len(cible["parents"]) >= 2: sys.exit("Cette personne a déjà deux parents dans l'arbre.")
    cible["parents"].append(p["id"])
else: sys.exit("Type de proposition inconnu.")
d["personnes"].append(p)
json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open("resultat.txt", "w").write(f"{nom} ({typ.lower()} de {cible['nom']})")
print("ajouté :", p["id"])
