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

def raw(path):
    return f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{path}"

def publish_media(uid, image_url, caption=None, story=False):
    params = {"image_url": image_url}
    if story: params["media_type"] = "STORIES"
    else: params["caption"] = caption
    cid = call("POST", f"{uid}/media", params)["id"]
    for _ in range(30):
        st = call("GET", cid, {"fields": "status_code"}).get("status_code")
        if st == "FINISHED": break
        if st in ("ERROR", "EXPIRED"): sys.exit(f"Contenedor en estado {st}")
        time.sleep(3)
    mid = call("POST", f"{uid}/media_publish", {"creation_id": cid})["id"]
    link = call("GET", mid, {"fields": "permalink"}).get("permalink")
    return mid, link

def wait(cid):
    for _ in range(30):
        st = call("GET", cid, {"fields": "status_code"}).get("status_code")
        if st == "FINISHED": return
        if st in ("ERROR", "EXPIRED"): sys.exit(f"Contenedor en estado {st}")
        time.sleep(3)

def publish_carousel(uid, urls, caption):
    kids = []
    for u in urls:
        c = call("POST", f"{uid}/media", {"image_url": u, "is_carousel_item": "true"})["id"]
        wait(c); kids.append(c)
    cid = call("POST", f"{uid}/media", {"media_type": "CAROUSEL", "children": ",".join(kids), "caption": caption})["id"]
    wait(cid)
    mid = call("POST", f"{uid}/media_publish", {"creation_id": cid})["id"]
    return mid, call("GET", mid, {"fields": "permalink"}).get("permalink")

def main():
    dry = "--dry-run" in sys.argv
    uid = os.environ["INSTAGRAM_USER_ID"]
    if "--check" in sys.argv:
        print(call("GET", uid, {"fields": "id,username"})); return
    q = json.load(open(QUEUE, encoding="utf-8"))
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    pend = [p for p in q if not p.get("published") and p.get("review") == "aprobado"]
    if "--id" in sys.argv:
        want = sys.argv[sys.argv.index("--id") + 1]
        pend = [p for p in pend if p["id"] == want]
    elif "--due" in sys.argv:
        # scheduled_at en UTC, formato 2026-12-14T19:55:00Z
        pend = [p for p in pend if p.get("scheduled_at") and p["scheduled_at"] <= now]
    elif "--all" not in sys.argv:
        pend = pend[:1]
    if not pend:
        print("Nada que publicar"); return
    for post in pend:
        print("Publicando:", post["id"])
        if dry: continue
        if post.get("type") == "story":
            sid, _ = publish_media(uid, raw(post["story_image"]), story=True)
            post["published"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            post["story_id"] = sid; print("  historia publicada:", sid)
            json.dump(q, open(QUEUE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            continue
        if post.get("type") == "carousel":
            mid, link = publish_carousel(uid, [raw(i) for i in post["images"]], post["caption"])
        else:
            mid, link = publish_media(uid, raw(post["image"]), post["caption"])
        post["published"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        post["media_id"], post["permalink"] = mid, link
        print("  post:", link)
        if post.get("story_image") and post.get("type") != "story":
            sid, _ = publish_media(uid, raw(post["story_image"]), story=True)
            post["story_id"] = sid; print("  historia publicada:", sid)
        json.dump(q, open(QUEUE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        time.sleep(5)

if __name__ == "__main__":
    main()
