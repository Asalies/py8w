import hashlib
import json
import re
from pathlib import Path

import requests

BASE = Path(__file__).parent
OUT  = BASE / "tmp_day18"

RE_HEADER_CHARSET = re.compile(r"charset\s*=\s*([\w-]+)", re.I)
RE_META_CHARSET   = re.compile(rb"""<meta[^>]+charset\s*=\s*["']?\s*([\w-]+)""", re.I)
RE_TITLE          = re.compile(r"<title[^>]*>(.*?)</title>", re. S | re.I)


def pick_encoding(resp):
    ct = resp.headers.get("Content-Type", "")
    m = RE_HEADER_CHARSET.search(ct)
    if m:
        return m.group(1).lower(), "第1层-响应头"

    m = RE_META_CHARSET.search(resp.content[:4096])
    if m:
        return m.group(1).decode("ascii").lower(), "第2层-meta"

    return (resp.apparent_encoding or "utf-8").lower(), "第3层-apparent"


def grab(url):
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
    resp.raise_for_status()
    return resp


def save_pair(html, info, enc):
    with open(OUT / "page.html", "w", encoding=enc, newline="") as f:
        f.write(html)
    with open(OUT / "info.json", "w", encoding="utf-8", newline="") as f:
        json.dump(info, f, ensure_ascii=False, indent=2)


def verify(url, enc, html):
    mem_bytes = html.encode(enc)
    mem_hash = hashlib.sha256(mem_bytes).hexdigest()

    disk_bytes = (OUT / "page.html").read_bytes()
    disk_hash = hashlib.sha256(disk_bytes).hexdigest()

    bytes_ok = (mem_hash == disk_hash)

    disk_text = disk_bytes.decode(enc, errors="replace")
    text_ok = (disk_text == html)

    return bytes_ok, text_ok


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for url in ("https://www.python.org", "http://www.baidu.com"):
        resp = grab(url)
        enc, layer = pick_encoding(resp)
        html = resp.content.decode(enc, errors="replace")

        m = RE_TITLE.search(html)
        title = m.group(1).strip() if m else "(无标题)"

        info = {"url": url, "encoding": enc, "layer": layer, "title": title}
        save_pair(html, info, enc)
        bytes_ok, text_ok = verify(url, enc, html)

        print(f"{url:30} {enc:8} {layer:14} {title[:20]:22} bytes_ok={bytes_ok} text_ok={text_ok}")


if __name__ == "__main__":
    main()
