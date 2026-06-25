from app.sheams.sheams import TransactionUpdate , TransactionCrete
from app.databese import get_transactions , create_transaction , get_transaction_id , delete , patch  , transaction_exists
import csv
from io import StringIO
from datetime import datetime
from fastapi import HTTPException
from app.log import logging

def new_transaction(transaction_id: int, data: TransactionUpdate):
    validate_date(data.date)

    new = data.model_dump(exclude_unset=True)
    new = {k: v for k, v in new.items() if v is not None}

    if not new:
        return {"message": "nothing to update"}

    patch(transaction_id, new)

    return {"success": True}

def get_transaction_service(transaction_id: int):
    row = get_transaction_id(transaction_id)

    if not row:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return row

def export():
    rows = get_transactions()
    file_path = "./app/transactions.csv"

    with open(file_path,'w',newline='') as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow([
                "id",
                "type",
                "amount",
                "category",
                "date",
                "comment"
            ])

        for row in rows:
              writer.writerow(row)

    return file_path


def validate_file(file):
    try:
        with file.file as f:
            content = f.read().decode("utf-8")
    except UnicodeDecodeError:
        logging.error("CSV is not UTF-8")
        raise HTTPException(422, "Файл не в UTF-8 или повреждён")

    if not content.strip():
        logging.error("Empty CSV file")
        raise HTTPException(422, "Пустой файл")

    reader = csv.DictReader(StringIO(content))

    if not reader.fieldnames:
        logging.error(f"Missing columns: {reader}")
        raise HTTPException(422, "Битый CSV (нет заголовков)")

    required_fields = {"type", "amount", "category", "date", "comment"}
    missing = required_fields - set(reader.fieldnames)

    if missing:
        raise HTTPException(422, f"Не хватает колонок: {', '.join(missing)}")


    return reader

def import_transactions(file):
    reader = validate_file(file)

    errors = []
    success = 0

    for i, row in enumerate(reader, start=1):
        try:
            transaction = TransactionCrete(**row)

            if transaction_exists(transaction):
                logging.warning(
                    f"Duplicate transaction skipped: {transaction}"
                )
                errors.append({
                    "row": i,
                    "error": "Transaction already exists",
                    "data": row
                })
                continue

            create_transaction(transaction)
            success += 1

        except Exception as e:
            logging.exception(
                f"Import error. Row {i}. Data={row}"
            )

            errors.append({
                "row": i,
                "error": str(e),
                "data": row
            })


    return {
        "inserted": success,
        "errors_count": len(errors),
        "errors": errors
    }

def delete_transaction_service(transaction_id: int):
    deleted = get_transaction_id(transaction_id)

    if not deleted:
        raise HTTPException(404, "Transaction not found")
    delete(transaction_id)


def patch_transaction_service(transaction_id: int, data):
    updated = get_transaction_id(transaction_id)

    if not updated:
        raise HTTPException(404, "Transaction not found")
    new_transaction(transaction_id, data)








def validate_date(date: str | None):
    if date is None:
        return

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=422,
            detail="Дата должна быть в формате YYYY-MM-DD и быть корректной"
        )