from pydantic import BaseModel, field_validator
from fastapi import HTTPException, status

from enum import Enum
from decimal import Decimal


class OrderStatus(str, Enum):
    CREATED = 'CREATED'
    CONFIRMED = 'CONFIRMED'
    PROCESSING = 'PROCESSING'
    COMPLETED = 'COMPLETED'
    CANCELLED = 'CANCELLED'


class PymentStatus(str, Enum):
    PENDING = 'PENDING'
    PAID = 'PAID'
    FAILED = 'FAILED'
    REFUNDED = 'REFUNDED'
    PERTIALLY_REFUNDED = 'PERTIALLY_REFUNDED'


class DeliveryStatus(str, Enum):
    PENDING = 'PENDING'
    PACKING = 'PACKING'
    SHIPPED = 'SHIPPED'
    IN_TRANSIT = 'IN_TRANSIT'
    DELIVERED = 'DELIVERED'
    RETURNED = 'RETURNED'    
    


class OrderSchema(BaseModel):
    user_id: int
    status: OrderStatus
    total_price: Decimal
    payment_status: PymentStatus
    delivery_status: DeliveryStatus


class OrderResponseSchema(OrderSchema):
    id: int
    
    

class OrderItemCreateSchema(BaseModel):
    product_id: int
    quantity: int

    @field_validator("quantity", mode="before")
    @classmethod
    def validate_quantity(cls, qty):
        if qty <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Количесто товаров не может быть 0 (или меньше нуля)"
            )
        return qty


class OrderCreateSchema(BaseModel):
    user_id: int
    items: list[OrderItemCreateSchema]

