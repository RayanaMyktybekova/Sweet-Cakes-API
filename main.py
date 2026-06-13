from fastapi import FastAPI
from mysite.api import user, review, product_image, product, category, auth
import uvicorn
from mysite.admin.setup import setup_admin
shop_app = FastAPI(
    title="Sweet Cakes API",
    version="1.0.0",
    description="Кондитердик дүкөндүн API"
)
shop_app.include_router(user.router)
shop_app.include_router(review.router)
shop_app.include_router(product.router)
shop_app.include_router(category.router)
shop_app.include_router(auth.router)
shop_app.include_router(product_image.router)
setup_admin(shop_app)

if __name__ == '__main__':
    uvicorn.run(shop_app, host="127.0.0.1", port=8000)
