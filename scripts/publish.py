#!/usr/bin/env python3
"""Publica en Instagram el siguiente post pendiente de queue.json.
Variables de entorno: INSTAGRAM_TOKEN, INSTAGRAM_USER_ID
Uso: python3 scripts/publish.py [--dry-run] [--check]
"""
import json, os, sys, time, urllib.request, urllib.parse, urllib.error

REPO = "MatiCoding/fuerza-asturiana"
BRANCH = "main"
API = "https://graph.facebook.com/v23.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "queue.json")

def call(method, path, params):
    params = dict(params, access_token=os.environ["INSTAGRAM_TOKEN"])
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    req = urllib.request.Request(url + ("?" + data.decode() if method == "GET" else ""),
                                 data=None if method == "GET" else data, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Error de la API ({e.code}): {e.read().decode()}")

def main():
    dry = "--dry-run" in sys.argv
    uid = os.environ["INSTAGRAM_USER_ID"]
    if "--check" in sys.argv:
        print(call("GET", uid, {"fields": "id,username"}))
        return
    q = json.load(open(QUEUE, encoding="utf-8"))
    post = next((p for p in q if not p.get("published") and p.get("review") == "aprobado"), None)
    if not post:
        print("No hay posts aprobados pendientes en queue.json"); return
    image_url = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{post['image']}"
    print("Publicando:", post["id"], image_url)
    if dry: print(post["caption"]); return
    c = call("POST", f"{uid}/media", {"image_url": image_url, "caption": post["caption"]})
    cid = c["id"]
    for _ in range(20):
        s = call("GET", cid, {"fields": "status_code"}).get("status_code")
        if s == "FINISHED": break
        if s in ("ERROR", "EXPIRED"): sys.exit(f"Contenedor en estado {s}")
        time.sleep(3)
    r = call("POST", f"{uid}/media_publish", {"creation_id": cid})
    post["published"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    post["media_id"] = r["id"]
    json.dump(q, open(QUEUE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("Publicado, media id:", r["id"])

if __name__ == "__main__":
    main()
