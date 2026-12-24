#!/usr/bin/env python3
"""Minimal OmniRoute client. Read credentials from the environment."""
import argparse
import ipaddress
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def endpoint():
    raw = os.environ.get("OMNIROUTE_URL", "").strip().rstrip("/")
    url = urlsplit(raw)
    if not url.hostname or url.username or url.password or url.query or url.fragment:
        raise ValueError("OMNIROUTE_URL muss eine Basisadresse ohne Zugangsdaten sein")
    try:
        loopback = ipaddress.ip_address(url.hostname).is_loopback
    except ValueError:
        loopback = url.hostname.lower() == "localhost"
    if url.scheme != "https" and not (url.scheme == "http" and loopback):
        raise ValueError("HTTPS erforderlich, ausser bei Loopback")
    return raw[:-3] if raw.endswith("/v1") else raw


def request(path, body=None):
    key = os.environ.get("OMNIROUTE_KEY", "")
    if "\r" in key or "\n" in key:
        raise ValueError("Ungültiger API-Schlüssel")
    headers = {"Accept": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    req = Request(endpoint() + path, data=data, headers=headers)
    with build_opener(NoRedirect).open(req, timeout=45) as response:
        payload = response.read(2097153)
    if len(payload) > 2097152:
        raise ValueError("Antwort überschreitet 2 MiB")
    return json.loads(payload)


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("models")
    chat = sub.add_parser("chat")
    chat.add_argument("--model", required=True)
    chat.add_argument("--allow-send", action="store_true")
    chat.add_argument("--max-tokens", type=int, default=512)
    args = parser.parse_args()
    if args.command == "models":
        result = request("/v1/models")
    else:
        if not args.allow_send:
            raise ValueError("Versand benötigt --allow-send")
        if not 1 <= args.max_tokens <= 8192 or not args.model.strip():
            raise ValueError("Modell und max-tokens prüfen")
        message = sys.stdin.read(1048577)
        if not message.strip() or len(message) > 1048576:
            raise ValueError("Nachricht fehlt oder ist zu lang")
        result = request("/v1/chat/completions", {"model": args.model,
            "messages": [{"role": "user", "content": message}], "max_tokens": args.max_tokens})
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except HTTPError as exc:
        sys.exit("HTTP-Fehler " + str(exc.code))
    except (URLError, OSError):
        sys.exit("Gateway nicht erreichbar oder Verbindung fehlgeschlagen")
    except (ValueError, TypeError) as exc:
        sys.exit(str(exc))
