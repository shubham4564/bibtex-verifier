import re, json, urllib.request, urllib.parse

bib = open("reference.bib", encoding="utf-8").read()
entries = re.split(r"\n(?=@)", bib)

for entry in entries:
    key = re.search(r"@\w+\{([^,]+),", entry)
    doi = re.search(r"doi\s*=\s*\{([^}]+)\}", entry, re.I)
    title = re.search(r"title\s*=\s*\{(.+?)\},?\n", entry, re.I)
    if not (key and doi):
        continue
    k, d = key.group(1).strip(), doi.group(1).strip()
    t = title.group(1).strip() if title else ""
    url = f"https://api.crossref.org/works/{urllib.parse.quote(d)}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "bib-check/1.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read())["message"]
            cr_title = data.get("title", [""])[0]
            print(f"[OK]   {k:22} | {d}")
            if t.lower()[:25] not in cr_title.lower():
                print(f"       BIB: {t}\n       CR : {cr_title}")
    except Exception as e:
        print(f"[FAIL] {k:22} | {d} | {e}")