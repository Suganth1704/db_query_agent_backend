from fastapi import FastAPI

from api.route import router

app = FastAPI(
    title='DB Query Agent',
    version='1.0.0',
    openapi_url='/api/v1/openapi.json',
    docs_url='/api/v1/docs'
)

app.include_router(router)


