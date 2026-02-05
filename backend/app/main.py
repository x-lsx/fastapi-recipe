from fastapi import FastAPI

from app.core.config import settings
from app.routes import user_routes, recipe_routes, category_routes, product_routes

app = FastAPI(
    title = settings.APP_NAME,
    debug = settings.DEBUG,
    docs_url = "/api/docs",
    redoc_url = "/api/redoc"
)

app.include_router(user_routes.router)
app.include_router(recipe_routes.router)
app.include_router(category_routes.router)
app.include_router(product_routes.router)

@app.get('/')
def root():
    return {
        'message': 'Welcome to fastapi shop API',
        'docs': '/api/docs',
    }

