import csv
def write_csv(rows, columns, path, delimiter=";"):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=delimiter, lineterminator="\n")
        w.writerow(columns)
        for vals in rows:
            w.writerow(["" if vals.get(c) is None else str(vals.get(c, "")) for c in columns])
