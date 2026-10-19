import csv
from io import StringIO


def parse_csv(text):

    #from https://cosmovexapps.com/articles/csv-files-explained
    text = text.lstrip("\ufeff")  # Excel adds a hidden BOM that breaks the first column name
    reader = csv.DictReader(StringIO(text))
    if not reader.fieldnames:
        raise ValueError("The CSV file is empty")
    return reader.fieldnames, list(reader)


def to_csv_text(columns, rows):
    out = StringIO()
    writer = csv.DictWriter(out, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()
