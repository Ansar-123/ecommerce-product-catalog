from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.database import Base, engine
from app.models.product import Product
from app.routes.product_routes import router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-commerce Product Catalog API",
    description="Authenticated CRUD API for managing products",
    version="1.0.0",
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
):
    return JSONResponse(
        status_code=400,
        content={
            "detail": exc.errors(),
        },
    )


app.include_router(router)


@app.get("/")
def root():
    return {"message": "E-commerce Product Catalog API is running"}