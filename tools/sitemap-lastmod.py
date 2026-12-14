"""Set the home page's <lastmod> in sitemap.xml to the newest 'added' date in
the published price list (the Live tab's CSV, address in DATA.sheetCsv), so the
date changes only when the prices really change. Run by the GitHub Action
in .github/workflows/sitemap.yml; safe to run by hand."""
import csv, io, json, re, sys, urllib.request

html = open("index.html", encoding="utf-8").read()
data = json.loads(re.search(r'<script id="DATA" type="application/json">(.*?)</script>', html, re.S).group(1))
dates = [data["updated"]]
if data.get("sheetCsv"):
    try:
        text = urllib.request.urlopen(data["sheetCsv"], timeout=30).read().decode("utf-8")
        dates += [r.get("added", "") for r in csv.DictReader(io.StringIO(text))]
    except Exception as e:
        print("Couldn't read the price sheet:", e)
newest = max(d for d in dates if re.fullmatch(r"\d{4}-\d\d-\d\d", d or ""))

sm = open("sitemap.xml", encoding="utf-8").read()
new = re.sub(r"(<loc>https://www\.steakbuddy\.ca/</loc><lastmod>)[^<]*(</lastmod>)", r"\g<1>" + newest + r"\2", sm)
if new != sm:
    open("sitemap.xml", "w", encoding="utf-8").write(new)
    print("Home page lastmod set to", newest)
else:
    print("No change")
