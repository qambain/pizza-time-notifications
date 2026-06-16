from fastapi import FastAPI
from models import NotificationRequest, NotificationMessage
from message_broker import MessageBroker


app = FastAPI(
    title="Pizza Time Notification API",
    description="API для создания уведомлений и отправки их в брокер сообщений",
    version="1.0.0"
)

broker = MessageBroker()
notification_counter = 1


@app.get("/")
def root():
    return {
        "service": "Pizza Time Notification API",
        "docs": "/docs"
    }


@app.post("/notifications", status_code=201)
def create_notification(request: NotificationRequest):
    global notification_counter

    notification = NotificationMessage(
        notification_id=notification_counter,
        order_id=request.order_id,
        client_id=request.client_id,
        email=request.email,
        subject="Ваш заказ готов",
        message=request.message,
        type=request.type,
        status="QUEUED"
    )

    notification_counter += 1

    broker.publish(notification.model_dump())

    return {
        "notification_id": notification.notification_id,
        "status": notification.status,
        "message": "Уведомление создано и помещено в очередь"
    }
