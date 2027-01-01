#!/usr/bin/env python3
"""Checks from your computer which servers of a VPN subscription answer.

    python3 check.py                          the list for Russia of vpn-free-russia
    python3 check.py list.txt                 a file or an address of a subscription
    python3 check.py list.txt --top 20        show only the 20 fastest
    python3 check.py list.txt --save ok.txt   write the servers that answered

Only the Python standard library. The program opens a connection to the port (and, for TLS links, makes
the handshake), then closes it. It does not log in to the server and does not send your traffic there.
"""
import argparse
import base64
import json
import socket
import ssl
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

DEFAULT = "https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt"
UDP = ("hysteria2", "hy2", "tuic", "wireguard")


def b64(text):
    text = text.strip().replace("-", "+").replace("_", "/")
    return base64.b64decode(text + "=" * (-len(text) % 4)).decode("utf-8", "replace")


def load(where):
    if where.startswith(("http://", "https://")):
        request = urllib.request.Request(where, headers={"User-Agent": "vpn-tools-russia"})
        with urllib.request.urlopen(request, timeout=30) as r:
            text = r.read(20_000_000).decode("utf-8", "replace")
    else:
        text = Path(where).read_text(encoding="utf-8")
    if "://" not in text:   # many subscriptions are one long base64 string
        text = b64("".join(text.split()))
    return [x.strip() for x in text.splitlines() if "://" in x and not x.startswith("#")]


def parse(link):
    """-> dict with protocol, host, port, sni (empty – no TLS handshake), name. None when the link is broken."""
    try:
        proto = link.split("://", 1)[0].lower()
        if proto == "vmess":
            v = json.loads(b64(link[8:].split("#")[0]))
            tls = v.get("tls") == "tls"
            return {"proto": proto, "host": v["add"], "port": int(v["port"]), "sni": (v.get("sni") or v.get("host") or v["add"]) if tls else "", "name": str(v.get("ps", ""))}
        if proto == "ss" and "@" not in link:
            link = "ss://" + b64(link[5:].split("#")[0]) + ("#" + link.split("#", 1)[1] if "#" in link else "")
        u = urlsplit(link)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        security = q.get("security", "tls" if proto == "trojan" else "")
        sni = (q.get("sni") or q.get("peer") or u.hostname) if security in ("tls", "reality") else ""
        return {"proto": "reality" if security == "reality" else proto, "host": u.hostname, "port": u.port, "sni": sni, "name": unquote(u.fragment)} if u.hostname and u.port else None
    except (ValueError, KeyError, TypeError, AttributeError):
        return None


def check(server, timeout):
    """-> (milliseconds or None, what happened)."""
    if server["proto"] in UDP:
        return None, "UDP, проверьте в приложении"
    start = time.perf_counter()
    try:
        with socket.create_connection((server["host"], server["port"]), timeout) as raw:
            if server["sni"]:
                context = ssl.create_default_context()
                context.check_hostname, context.verify_mode = False, ssl.CERT_NONE   # only the fact of an answer matters here
                with context.wrap_socket(raw, server_hostname=server["sni"]):
                    pass
        return round((time.perf_counter() - start) * 1000), "отвечает"
    except socket.gaierror:
        return None, "адрес не найден"
    except (TimeoutError, socket.timeout):
        return None, "нет ответа"
    except ConnectionRefusedError:
        return None, "порт закрыт"
    except (ssl.SSLError, ConnectionError):
        return None, "соединение оборвано"
    except (OSError, UnicodeError):
        return None, "сеть недоступна"


def main():
    p = argparse.ArgumentParser(description="Какие серверы из подписки отвечают с этого компьютера")
    p.add_argument("source", nargs="?", default=DEFAULT, help="файл или адрес подписки")
    p.add_argument("--top", type=int, default=15, help="сколько самых быстрых показать")
    p.add_argument("--save", help="файл для серверов, которые ответили")
    p.add_argument("--timeout", type=float, default=4, help="сколько секунд ждать ответа")
    p.add_argument("--threads", type=int, default=30, help="сколько серверов проверять сразу")
    a = p.parse_args()
    try:
        links = load(a.source)
    except (OSError, ValueError) as e:
        sys.exit(f"Список не открылся: {e}")
    servers = [(x, s) for x in dict.fromkeys(links) if (s := parse(x))]
    print(f"Серверов в списке: {len(links)}, проверяю {len(servers)}…")
    with ThreadPoolExecutor(max(1, min(a.threads, 100))) as pool:
        results = list(pool.map(lambda x: check(x[1], a.timeout), servers))
    good = sorted(((ms, x, s) for (x, s), (ms, _) in zip(servers, results) if ms is not None), key=lambda r: r[0])
    for ms, _, s in good[:a.top]:
        print(f"{ms:>6} мс  {s['proto']:<9} {s['host']}:{s['port']}  {s['name'][:40]}")
    reasons = {}
    for ms, why in results:
        reasons[why] = reasons.get(why, 0) + 1
    print("\nИтог: " + ", ".join(f"{k} – {v}" for k, v in sorted(reasons.items(), key=lambda x: -x[1])))
    if a.save and good:
        Path(a.save).write_text("\n".join(x for _, x, _ in good) + "\n", encoding="utf-8")
        print(f"Сохранено в {a.save}: {len(good)}")


if __name__ == "__main__":
    main()
