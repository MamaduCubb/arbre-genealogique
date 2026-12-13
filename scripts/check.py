import json, sys
d = json.load(open("data/arbre.json", encoding="utf-8"))
P = {}
err = []
for p in d["personnes"]:
    if not p.get("nom", "").strip(): err.append(f"nom vide : {p.get('id')}")
    if p["id"] in P: err.append(f"id en double : {p['id']}")
    P[p["id"]] = p
for p in P.values():
    if len(p["parents"]) > 2: err.append(f"plus de 2 parents : {p['id']}")
    for q in p["parents"] + ([p["conjoint_de"]] if p.get("conjoint_de") else []):
        if q not in P: err.append(f"{p['id']} cite un id inconnu : {q}")
    if p.get("fratrie") and p["fratrie"] not in P: err.append(f"{p['id']} : fratrie inconnue")
    seen, cur = set(), p
    while cur["parents"]:
        if cur["id"] in seen: err.append(f"boucle dans les parents : {p['id']}"); break
        seen.add(cur["id"]); cur = P.get(cur["parents"][0], {"parents": [], "id": ""})
print("\n".join(err) or f"OK : {len(P)} personnes")
sys.exit(1 if err else 0)
