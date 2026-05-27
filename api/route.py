from fastapi import APIRouter

from api.schema import *


router = APIRouter(
    prefix='/api/v1',
    tags=['query']
)

@router.get('/health')
def health():
    return {'message':'Health is okay!'}