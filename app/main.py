from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
from .database import Base, engine
from .routers import auth, transactions
from .routers import auth, transactions, categories
from .routers import analytics

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Tracker API")

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    ) 

app.include_router(auth.router)
app.include_router(transactions.router)
app.include_router(categories.router)
app.include_router(analytics.router)
