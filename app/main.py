from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

# Import routers
from app.routes.users import router as users_router
from app.routes.records import router as records_router
from app.routes.dashboard import router as dashboard_router

app = FastAPI(title="Finance Dashboard Backend")

# Register routers
app.include_router(users_router)
app.include_router(records_router)
app.include_router(dashboard_router)

# Custom validation exception handler (as per decisions)
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=400,
        content={"detail": exc.errors(), "body": exc.body},
    )

@app.get("/")
def read_root():
    return {"message": "Finance Dashboard Backend is running"}
