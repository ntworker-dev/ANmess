from fastapi import APIRouter

router = APIRouter(prefix="/api")


@router.get("/health")
def health() -> dict[str, bool]:
    return {"ok": True}

@router.post("/users")
def create_user():
    