from .views import UserProfileAdmin, CategoryAdmin, ProductAdmin , ProductImageAdmin, ReviewAdmin
from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine
from ..database.models import UserProfile


def setup_admin(shop_app: FastAPI):
    admin = Admin(shop_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CategoryAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ProductImageAdmin)
    admin.add_view(ReviewAdmin)
