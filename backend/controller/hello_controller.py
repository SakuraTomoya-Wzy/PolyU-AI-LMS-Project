from fastapi import APIRouter

from service.hello_service import HelloService



router = APIRouter()
hello_service = HelloService()

@router.post("/")
def read_root():
    return hello_service.get_hello()

