# Pizza Time Notifications

Проект для практической работы 5 по дисциплине "Архитектура информационных систем".

Проект демонстрирует систему рассылки уведомлений с использованием брокера сообщений.

## Состав проекта

- `notification_api.py` - первое приложение. FastAPI-сервис, который принимает уведомление через API и помещает его в очередь.
- `notification_worker.py` - второе приложение. Worker, который извлекает сообщение из очереди и имитирует отправку email.
- `message_broker.py` - учебная имитация брокера сообщений.
- `models.py` - модели данных.
- `notifications_queue.json` - файл очереди сообщений, создается автоматически.
- `sent_notifications.log` - лог отправленных уведомлений, создается автоматически.

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск API

```bash
uvicorn notification_api:app --reload
```

После запуска Swagger доступен по адресу:

```text
http://127.0.0.1:8000/docs
```

## Запуск Worker

Во втором терминале:

```bash
python notification_worker.py
```

## Пример запроса

POST `/notifications`

```json
{
  "order_id": 25,
  "client_id": 7,
  "email": "client@example.com",
  "message": "Ваш заказ №25 готов. Заберите его на стойке выдачи Pizza Time.",
  "type": "EMAIL"
}
```

## Описание логики

1. Kitchen Service сообщает, что заказ готов.
2. Notification API получает запрос на отправку уведомления.
3. Notification API помещает сообщение в очередь.
4. Notification Worker извлекает сообщение из очереди.
5. Email Service имитирует отправку письма клиенту.

В реальной системе вместо учебного класса `MessageBroker` можно использовать RabbitMQ, Kafka или другой брокер сообщений.
