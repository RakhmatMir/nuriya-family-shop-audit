"""Собирает index.html и таблицы CSV из data.json."""
import csv, json, pathlib
here = pathlib.Path(__file__).parent
data = json.loads((here / "data.json").read_text(encoding="utf-8"))
html = (here / "template.html").read_text(encoding="utf-8")
(here / "index.html").write_text(html.replace("__DATA__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
def dump(name, rows, cols, heads):
    with open(here / name, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(heads)
        for r in rows: w.writerow(["" if r.get(c) is None else r.get(c) for c in cols])
dump("kanaly.csv", data["channels"], ["name","user","region","type","subs","note"], ["Канал","Username","Регион","Сфера","Подписчики","Заметка"])
dump("sayty.csv", data["sites"], ["name","url","kind","who","note"], ["Сайт","Адрес","Тип","Для кого","Заметка"])
print("ok")
