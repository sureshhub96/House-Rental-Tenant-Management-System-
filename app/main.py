from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.database import engine, Base

# Load models
from app.models import user, house, tenant, payment

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="House Rental & Tenant Management System",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def error_handler(request: Request, call_next):
    try:
        return await call_next(request)

    except Exception as e:
        print("ERROR:", e)

        return JSONResponse(
            status_code=500,
            content={
                "detail": "Internal Server Error",
                "error": str(e)
            }
        )


# Import only available routes

from app.routes import auth
from app.routes import house
from app.routes import tenant
from app.routes import payment
from app.routes import report

app.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)


app.include_router(
    house.router,
    prefix="/houses",
    tags=["Houses"]
)


app.include_router(
    tenant.router,
    prefix="/tenants",
    tags=["Tenants"]
)


app.include_router(
    payment.router,
    prefix="/payments",
    tags=["Payments"]
)

app.include_router(
    report.router,
    prefix="/reports",
    tags=["Reports"]
)


@app.get("/")
def root():
    return {
        "message": "House Rental API Running"
    }
