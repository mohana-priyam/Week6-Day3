
import csv
import re
from pathlib import Path


REQUIRED_FIELDS = [
    "company",
    "contact_name",
    "email",
    "industry",
    "size"
]


def valid_email(email):

    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    return re.match(pattern, email) is not None


def load_prospects(file_path):

    valid_prospects = []
    invalid_rows = []

    with open(
        file_path,
        "r",
        encoding="utf-8",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames or not all(
            field in reader.fieldnames
            for field in REQUIRED_FIELDS
        ):
            raise ValueError("CSV is missing required columns")

        for row_number, row in enumerate(reader, start=2):

            errors = []

            for field in REQUIRED_FIELDS:

                if not row.get(field, "").strip():
                    errors.append(f"Missing {field}")

            email = row.get("email", "").strip()

            if email and not valid_email(email):
                errors.append("Invalid email")

            if errors:

                invalid_rows.append({
                    "row": row_number,
                    "data": row,
                    "errors": errors
                })

            else:

                valid_prospects.append(row)

    print(
        f"Loaded {len(valid_prospects) + len(invalid_rows)} prospects "
        f"({len(invalid_rows)} invalid row skipped)"
    )

    print("\nINVALID ROWS")

    for item in invalid_rows:

        print(
            f"Row {item['row']}: "
            f"{item['errors']} | {item['data']}"
        )

    return valid_prospects, invalid_rows


if __name__ == "__main__":

    csv_file = Path(__file__).parent / "prospects.csv"

    prospects, invalid = load_prospects(csv_file)

    print(f"\nValid prospects: {len(prospects)}")