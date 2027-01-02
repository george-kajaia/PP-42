from fastapi import FastAPI, Depends
from routers import user_routers
from routers import product_routers
from routers import order_routers
from routers import auth_routers

app = FastAPI()

app.include_router(user_routers)
app.include_router(product_routers)
app.include_router(order_routers)
app.include_router(auth_routers)