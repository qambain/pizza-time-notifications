from pydantic import BaseModel, EmailStr
from typing import Literal


class NotificationRequest(BaseModel):
    order_id: int
    client_id: int
    email: EmailStr
    message: str
    type: Literal["EMAIL"] = "EMAIL"


class NotificationMessage(BaseModel):
    notification_id: int
    order_id: int
    client_id: int
    email: EmailStr
    subject: str
    message: str
    type: Literal["EMAIL"] = "EMAIL"
    status: Literal["QUEUED", "SENT", "ERROR"] = "QUEUED"
