from fastapi import APIRouter , UploadFile, File , Depends
from fastapi.responses import FileResponse
from app.sheams.sheams import (
    TransactionUpdate,
    TransactionCrete,
    TransactionFilter
)
from app.databese import  get_transactions , create_transaction , get_transaction_id , delete ,patch , stats
from app.service.service import new_transaction , export , import_transactions , get_transaction_service , delete_transaction_service , patch_transaction_service

from app.auth import verify_api_key

router = APIRouter(prefix="/transactions")


@router.get("/", tags=["GET"])
def get_all(filters: TransactionFilter = Depends()):
    return get_transactions(filters)

@router.get("/stats", tags=["GET"])
def get_stats():
    return stats()

@router.get("/export_to_csv", tags=["GET"])
def export_to_csv():
    file_path = export()
    return FileResponse(
        path=file_path,
        filename="transactions.csv",
        media_type="text/csv"
    )

@router.get("/{transaction_id}", tags=["GET"])
def get_transaction(transaction_id: int):
    return get_transaction_service(transaction_id)

@router.post("/", tags=["POST"])
def create_Transaction(transaction: TransactionCrete):
    create_transaction(transaction)
    return {"status": "ok"}

@router.post("/import",tags=["POST"])
def import_csv(file: UploadFile):
    return import_transactions(file)


@router.patch("/{transaction_id}", tags=["PATCH"])
def patch_transaction(transaction_id: int, transaction: TransactionUpdate):
    return new_transaction(transaction_id, transaction)

@router.delete("/{transaction_id}", tags=["DELETE"])
def delete_transaction(transaction_id: int):
    delete_transaction_service(transaction_id)
    return {"status": "ok"}




