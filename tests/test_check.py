import base64, json, socket, sys, threading, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check  # noqa: E402


class Check(unittest.TestCase):
    def test_links(self):
        vmess = "vmess://" + base64.b64encode(json.dumps({"add": "a.b", "port": "443", "tls": "tls", "sni": "c.d", "ps": "N"}).encode()).decode()
        ss = "ss://" + base64.b64encode(b"aes-256-gcm:pw@1.2.3.4:8388").decode() + "#S"
        got = [check.parse(x) for x in ("vless://id@1.1.1.1:443?security=reality&sni=x.y#%D0%90", vmess, ss, "trojan://p@h.i:443", "vless://broken", "vmess://!!")]
        self.assertEqual([(g["proto"], g["host"], g["port"], g["sni"]) if g else None for g in got], [("reality", "1.1.1.1", 443, "x.y"), ("vmess", "a.b", 443, "c.d"), ("ss", "1.2.3.4", 8388, ""), ("trojan", "h.i", 443, "h.i"), None, None])
        self.assertEqual(got[0]["name"], "А")

    def test_open_and_closed_port(self):
        s = socket.create_server(("127.0.0.1", 0))
        port = s.getsockname()[1]
        threading.Thread(target=lambda: s.accept(), daemon=True).start()
        server = {"proto": "ss", "host": "127.0.0.1", "port": port, "sni": ""}
        self.assertEqual(check.check(server, 2)[1], "отвечает")
        s.close()
        self.assertIn(check.check(server, 2)[1], ("порт закрыт", "нет ответа"))   # Windows retries until the time is out
        self.assertIsNone(check.check(server | {"proto": "hy2"}, 2)[0])


if __name__ == "__main__":
    unittest.main()
