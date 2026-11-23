
# -*- coding: utf-8 -*-
"""day18.py —— 抓页面 -> 判编码 -> 存整页 -> 读回验证

修正点：
  1) fetch 里把整页 HTML 存进 report["html"]，save_all 写整页（原来只写 50 字片段 -> "不全"）
  2) "故意读错"的对比锚点改用真正的中日韩汉字 (0x4E00~0x9FFF)，python.org 也能演示乱码差异
  3) 顶部 reconfigure stdout 为 utf-8，防 Windows 控制台中途 UnicodeEncodeError 崩
"""
import json
import re
import sys
from pathlib import Path

import requests

# 防 Windows 控制台 cp936 编不出某些字符 -> print 中途崩 -> "结果不全"
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BASE = Path(__file__).parent
DATA = BASE / "data"

URLS = [
    "https://www.python.org",     # 第一层
    "http://www.baidu.com",       # 第二层
]

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

RE_HEADER_CHARSET = re.compile(r"charset\s*=\s*([\w-]+)", re.I)
RE_META_CHARSET = re.compile(rb"""<meta[^>]+charset\s*=\s*["\']?\s*([\w-]+)""", re.I)
RE_TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)


def pick_encoding(resp):
    """返回 (最终编码, 走了哪一层, 证据)。

    坑：不能拿 get_encoding_from_headers() 判断"响应头有没有写 charset"。
    它对 text/html（不带 charset）会返回 ISO-8859-1，那是猜测不是声明。
    判第一层必须自己在原始 Content-Type 字符串里找 charset=。
    """
    ctype = resp.headers.get("Content-Type") or ""

    m = RE_HEADER_CHARSET.search(ctype)          # 第1层：响应头真写了 charset
    if m:
        return m.group(1).lower(), "第1层-响应头", {}

    m = RE_META_CHARSET.search(resp.content[:4096])   # 第2层：meta
    if m:
        enc = m.group(1).decode("ascii", "replace").lower()
        return enc, "第2层-meta", {"meta": enc}

    enc = resp.apparent_encoding or "utf-8"      # 第3层：兜底
    return enc.lower(), "第3层-apparent", {"apparent": enc}


def cjk_index(text):
    """第一个真正 CJK 汉字的位置。找不到返回 -1。

    用 ord(ch)>127 找到的往往是花引号 ’/— 这种纯标点，周围全 ASCII，
    用 gbk 解也不会乱，演示不出"读错"。必须定位到真汉字才说明问题。
    """
    for k, ch in enumerate(text):
        if "\u4e00" <= ch <= "\u9fff":
            return k
    return -1


def fetch(url):
    report = {"url": url}
    try:
        resp = requests.get(url, timeout=8, headers=UA)
        resp.raise_for_status()
    except requests.RequestException as e:
        report["error"] = f"{type(e).__name__}: {e}"
        return report

    enc, layer, ev = pick_encoding(resp)
    resp.encoding = enc

    right = resp.text
    wrong_full = resp.content.decode("gbk", errors="replace")

    t = RE_TITLE.search(right)
    title = t.group(1).strip() if t else ""

    i = cjk_index(right)              # 锚点=真汉字；-1 表示这页没有中文正文
    report.update({
        "status": resp.status_code,
        "content_type": resp.headers.get("Content-Type"),
        "layer": layer,
        "has_header_charset": layer == "第1层-响应头",
        "meta": ev.get("meta"),
        "apparent": resp.apparent_encoding,
        "encoding": enc,
        "bytes": len(resp.content),
        "title": title,
        "html": right,                  # 修正1：整页 HTML 进 report
        "right_seg": right[i:i + 60] if i >= 0 else "",
        "wrong_seg": wrong_full[i:i + 60] if i >= 0 else "",
        "error": None,
    })
    return report


def show(rep):
    print("=" * 76)
    print("URL           :", rep["url"])
    if rep.get("error"):
        print("  XX", rep["error"])
        return
    print("  状态码       :", rep["status"])
    print("  Content-Type :", repr(rep["content_type"]))
    print("  头里有charset:", "有" if rep["has_header_charset"] else "没有")
    print("  meta 声明    :", rep["meta"] or "(无)")
    print("  apparent     :", rep["apparent"])
    print("  最终 encoding:", rep["encoding"], " <-", rep["layer"])
    print("  字节数       :", rep["bytes"], " 整页字符数:", len(rep["html"]))
    print()
    print("  title        :", repr(rep["title"][:60]))
    if rep["right_seg"]:
        print("  用对的编码读 :", repr(rep["right_seg"]))
        print("  用 gbk 读错  :", repr(rep["wrong_seg"]))
        print("  两者一样吗   :", rep["right_seg"] == rep["wrong_seg"],
              "（汉字处不一样才对，说明读错会乱）")
    else:
        print("  （本页正文无 CJK 汉字，跳过读错对比）")


def save_all(reports):
    """存盘：整页 html 用 newline='' 保字节级还原；json 用 ensure_ascii=False。"""
    DATA.mkdir(parents=True, exist_ok=True)

    for i, rep in enumerate(reports, 1):
        if rep.get("error"):
            continue
        p = DATA / f"page{i}.html"
        # 修正1：写整页 rep["html"]，不是 50 字片段
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(rep["html"])
        with open(p, "r", encoding="utf-8", newline="") as f:
            back = f.read()
        print(f"  page{i}.html  整页 {len(rep['html'])} 字符，读回一致 = {back == rep['html']}")

    jp = DATA / "info.json"
    # info.json 不存整页 html（太大），存除 html 外的元信息
    slim = [{k: v for k, v in r.items() if k != "html"} for r in reports]
    with open(jp, "w", encoding="utf-8", newline="") as f:
        json.dump(slim, f, ensure_ascii=False, indent=2)

    with open(jp, "r", encoding="utf-8", newline="") as f:
        loaded = json.load(f)

    zh = [r["title"] for r in loaded if r.get("title")]
    dumped_false = json.dumps(loaded, ensure_ascii=False)
    dumped_true = json.dumps(loaded, ensure_ascii=True)
    has_zh = any(ord(ch) > 127 for ch in dumped_false)
    escaped = "\\u" in dumped_true and "\\u" not in dumped_false
    print(f"  info.json     {len(slim)} 条，读回一致 = {loaded == slim}")
    print(f"  中文原样保留 = {has_zh}")
    print(f"  ensure_ascii 生效（True 出 \\u，False 不出）= {escaped}")
    if zh:
        print("  证据：title 里有中文 ->", [x for x in zh if any(ord(c) > 127 for c in x)])


def main():
    reports = []
    for url in URLS:
        rep = fetch(url)
        show(rep)
        reports.append(rep)
        print()

    print("=" * 76)
    print("落盘 + 读回验证")
    print("=" * 76)
    save_all(reports)
    print()

    print("=" * 76)
    print("走的分支汇总")
    print("=" * 76)
    layers = set()
    for rep in reports:
        if rep.get("error"):
            print(f"  {rep['url']:<28} 失败")
        else:
            layers.add(rep["layer"])
            print(f"  {rep['url']:<28} {rep['layer']}")
    print()
    print("  两url走不同分支 =", len(layers) == len([r for r in reports if not r.get('error')]), "->", layers)


if __name__ == "__main__":
    main()
