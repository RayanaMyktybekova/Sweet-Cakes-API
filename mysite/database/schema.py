from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, List
from datetime import datetime
from decimal import Decimal

from ..database.models import UserRole, OrderStatus, PaymentMethod, PaymentStatus, DiscountType



class RegisterInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone: Optional[str] = None



class UserLoginInputSchema(BaseModel):
    email: EmailStr
    password: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    phone: Optional[str] = None
    role: UserRole
    email_verified_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True


class TokenOutSchema(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'


class RefreshTokenInputSchema(BaseModel):
    refresh_token: str



class CategoryInputSchema(BaseModel):
    name: str
    slug: str
    image_url: Optional[str] = None
    sort_order: int = 0
    is_active: bool = True


class CategoryOutSchema(BaseModel):
    id: int
    name: str
    slug: str
    image_url: Optional[str] = None
    sort_order: int
    is_active: bool

    class Config:
        from_attributes = True



class ProductInputSchema(BaseModel):
    category_id: int
    name: str
    description: Optional[str] = None
    price: Decimal
    weight_g: Optional[int] = None
    stock_qty: int = 0
    ingredients: Optional[str] = None
    allergens: Optional[str] = None
    calories: Optional[int] = None
    is_active: bool = True


class ProductUpdateSchema(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[Decimal] = None
    stock_qty: Optional[int] = None
    is_active: Optional[bool] = None


class ProductImageOutSchema(BaseModel):
    id: int
    image: str
    product_id: int

    class Config:
        from_attributes = True


class ProductOutSchema(BaseModel):
    id: int
    category_id: int
    name: str
    description: Optional[str] = None
    price: Decimal
    weight_g: Optional[int] = None
    stock_qty: int
    ingredients: Optional[str] = None
    allergens: Optional[str] = None
    calories: Optional[int] = None
    rating_avg: float
    reviews_count: int
    is_active: bool
    created_at: datetime
    images: List[ProductImageOutSchema] = []
    category: CategoryOutSchema

    class Config:
        from_attributes = True


class ProductListOutSchema(BaseModel):
    id: int
    category_id: int
    name: str
    price: Decimal
    rating_avg: float
    reviews_count: int
    stock_qty: int
    images: List[ProductImageOutSchema] = []

    class Config:
        from_attributes = True


class PaginatedProductsSchema(BaseModel):
    items: List[ProductListOutSchema]
    total: int
    page: int
    page_size: int
    pages: int


class ProductImageInputSchema(BaseModel):
    image: str
    product_id: int



class ReviewInputSchema(BaseModel):
    rating: int
    comment: Optional[str] = None

    @field_validator('rating')
    @classmethod
    def validate_rating(cls, v: int) -> int:
        if not 1 <= v <= 5:
            raise ValueError('Рейтинг 1ден 5ке чейин болушу керек')
        return v


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    rating: int
    comment: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True



class OrderItemInputSchema(BaseModel):
    product_id: int
    quantity: int




class OrderItemOutSchema(BaseModel):
    id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    total_price: Decimal

    class Config:
        from_attributes = True


class OrderInputSchema(BaseModel):
    items: List[OrderItemInputSchema]
    delivery_address: str
    delivery_time: datetime
    payment_method: PaymentMethod
    notes: Optional[str] = None
    promo_code: Optional[str] = None



class OrderOutSchema(BaseModel):
    id: int
    user_id: Optional[int] = None
    status: OrderStatus
    delivery_address: str
    delivery_time: datetime
    payment_method: PaymentMethod
    payment_status: PaymentStatus
    subtotal: Decimal
    delivery_fee: Decimal
    discount: Decimal
    total: Decimal
    notes: Optional[str] = None
    items: List[OrderItemOutSchema] = []
    created_at: datetime

    class Config:
        from_attributes = True



class PromoCheckInputSchema(BaseModel):
    code: str
    order_amount: Decimal


class PromoCheckOutSchema(BaseModel):
    valid: bool
    discount_type: Optional[DiscountType] = None
    discount_value: Optional[Decimal] = None
    final_discount: Optional[Decimal] = None


class PromoCreateInputSchema(BaseModel):
    code: str
    discount_type: DiscountType
    discount_value: Decimal
    min_order_amount: Decimal = Decimal('0')
    max_uses: Optional[int] = None
    expires_at: Optional[datetime] = None



UserLoginSchema = UserLoginInputSchema
UserLoginInputSchema.model_rebuild()
class UserProfileInputSchema(BaseModel):
    username: str
    email: str