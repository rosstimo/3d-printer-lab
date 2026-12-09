#!/usr/bin/env python3
"""Read-only Moonraker snapshot; run on printer host and retain output privately."""
import argparse
import datetime
import json
import urllib.error
import urllib.parse
import urllib.request


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def snapshot(base, opener=None):
    parsed = urllib.parse.urlsplit(base)
    if (parsed.scheme not in ("http", "https") or not parsed.hostname
            or parsed.username or parsed.password or parsed.query or parsed.fragment
            or parsed.path not in ("", "/")):
        raise ValueError("Supply an HTTP(S) origin, without credentials or path")
    base = base.rstrip("/")
    opener = opener or urllib.request.build_opener(
        urllib.request.ProxyHandler({}), NoRedirect())
    records = {}
    def get(name, path):
        entry = {"method": "GET", "path": path, "started_at": now()}
        records[name] = entry
        try:
            req = urllib.request.Request(base + path, method="GET")
            with opener.open(req, timeout=20) as response:
                entry["http_status"] = response.status
                entry["body"] = json.load(response)
            body = entry["body"]
            entry["status"] = ("ok" if isinstance(body, dict) and
                               "result" in body and "error" not in body else "error")
        except (OSError, ValueError) as exc:
            entry.update(status="error", error=str(exc))
            if isinstance(exc, urllib.error.HTTPError):
                entry["http_status"] = exc.code
        entry["finished_at"] = now()
        return entry
    started = now()
    get("server_info", "/server/info")
    get("server_config", "/server/config")
    get("printer_info", "/printer/info")
    listed = get("object_list", "/printer/objects/list")
    get("database_list", "/server/database/list")
    objects = []
    missing = []
    if listed["status"] == "ok":
        candidate = listed["body"]["result"].get("objects", [])
        if isinstance(candidate, list) and all(isinstance(n, str) for n in candidate):
            objects = sorted(set(candidate))
    if objects:
        query = "&".join(urllib.parse.quote(n, safe="") for n in objects)
        result = get("object_snapshot", "/printer/objects/query?" + query)
        returned = (result["body"]["result"].get("status", {})
                    if result["status"] == "ok" else {})
        missing = sorted(set(objects) - set(returned))
    return {"schema_version": 1, "kind": "moonraker-snapshot",
            "started_at": started, "finished_at": now(), "origin": base,
            "objects_requested": objects, "objects_missing": missing,
            "coverage": "review" if not objects or missing or
            any(r["status"] != "ok" for r in records.values()) else "complete_for_listed_objects",
            "requests": records,
            "limitations": ["Point-in-time observations, not a print trace.",
                            "Only exposed status fields, not every firmware setting.",
                            "No database contents captured; output may contain secrets."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="http://127.0.0.1:7125")
    args = parser.parse_args()
    print(json.dumps(snapshot(args.base), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
