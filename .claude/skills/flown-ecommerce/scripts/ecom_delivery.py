#!/usr/bin/env python3
"""Small Ecom Delivery client (ecom-dz.net).

Endpoints follow the open-source courier-dz package, not official documentation.
Credentials come from ECOM_DELIVERY_TOKEN and ECOM_DELIVERY_KEY.
create and ship only preview unless --confirm is given.

parcels.json: [{"name","phone","address","wilaya","commune","product","total",
                "order_id", optional "stopdesk" (true/false),"desk_code","phone2","note"}]
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = os.environ.get("ECOM_DELIVERY_URL", "https://ecom-dz.net").rstrip("/")
NEEDED = ("name", "phone", "address", "wilaya", "commune", "product", "total", "order_id")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Never forward the credentials to another address."""
    def redirect_request(self, *args):
        return None


def call(method, path, body=None):
    token, key = os.environ.get("ECOM_DELIVERY_TOKEN"), os.environ.get("ECOM_DELIVERY_KEY")
    if not token or not key:
        sys.exit("Set ECOM_DELIVERY_TOKEN and ECOM_DELIVERY_KEY first.")
    req = urllib.request.Request(
        f"{BASE}/Api_v1/{urllib.parse.quote(path, safe='/?=&')}", method=method,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Token": token, "Key": key, "Content-Type": "application/json",
                 "Accept": "application/json"})
    warn = "" if method == "GET" else " Check in Ecom Delivery before trying again: it may have gone through."
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=30) as r:
            raw = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        sys.exit(f"Ecom Delivery refused: HTTP {e.code}. {e.read()[:300].decode('utf-8', 'replace')}"
                 + (warn if e.code >= 500 else ""))
    except OSError as e:
        sys.exit(f"No answer from Ecom Delivery: {e}.{warn}")
    try:
        return json.loads(raw)
    except ValueError:
        sys.exit(f"Unexpected answer (not JSON).{warn}")


def parcel(d, i):
    missing = [k for k in NEEDED if d.get(k) in (None, "")]
    if missing:
        sys.exit(f"Parcel {i}: missing {', '.join(missing)}")
    if not str(d["wilaya"]).isdigit() or int(d["wilaya"]) < 1:
        sys.exit(f"Parcel {i}: wilaya must be its number, e.g. 16")
    try:
        ok = float(d["total"]) >= 0
    except (TypeError, ValueError):
        ok = False
    if not ok:
        sys.exit(f"Parcel {i}: total must be an amount in DA")
    if not isinstance(d.get("stopdesk", False), bool):
        sys.exit(f"Parcel {i}: stopdesk must be true or false")
    out = {"Echange": 0, "Stopdesk": int(d.get("stopdesk", False)), "NomComplet": d["name"],
           "Mobile_1": str(d["phone"]), "Adresse": d["address"], "Wilaya": str(d["wilaya"]),
           "Commune": d["commune"], "Article": d["product"], "Total": str(d["total"]),
           "ID_Externe": str(d["order_id"]), "Ref_Article": str(d["order_id"])}
    for src, dst in (("desk_code", "CodeStopdesk"), ("phone2", "Mobile_2"), ("note", "NoteFournisseur")):
        if d.get(src):
            out[dst] = str(d[src])
    return out


def show(x):
    print(json.dumps(x, ensure_ascii=False, indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("check", help="test the credentials")
    s.add_parser("track", help="current state of parcels").add_argument("tracking", nargs="+")
    s.add_parser("history", help="steps of one parcel").add_argument("tracking")
    c = s.add_parser("create", help="create parcels from a JSON file")
    c.add_argument("file")
    h = s.add_parser("ship", help="mark parcels ready to ship")
    h.add_argument("tracking", nargs="+")
    for x in (c, h):
        x.add_argument("--confirm", action="store_true", help="really do it")
    a = p.parse_args()

    if a.cmd == "check":
        call("GET", "Colis?limit=1")
        print("Connected.")
    elif a.cmd == "track":
        show(call("POST", "Colis/Liste", {"Colis": [{"Tracking": t} for t in a.tracking]}))
    elif a.cmd == "history":
        show(call("GET", f"Historique/Tracking/{a.tracking}"))
    elif a.cmd == "create":
        with open(a.file, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list) or not data:
            sys.exit("The file must hold a list of parcels.")
        body = {"Colis": [parcel(d, i) for i, d in enumerate(data, 1)]}
        ids = [c["ID_Externe"] for c in body["Colis"]]
        if len(set(ids)) != len(ids):
            sys.exit("The same order_id appears twice.")
        if a.confirm:
            show(call("POST", "Colis", body))
        else:
            show(body)
            print(f"PREVIEW: {len(ids)} parcel(s), nothing sent. Add --confirm to create.")
    elif a.cmd == "ship":
        if a.confirm:
            show(call("PUT", "aExpédier", {"Colis": [{"Tracking": t} for t in a.tracking]}))
        else:
            print(f"PREVIEW: would mark ready to ship: {', '.join(a.tracking)}. Add --confirm to do it.")


if __name__ == "__main__":
    main()
