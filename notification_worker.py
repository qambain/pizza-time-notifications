import time
from datetime import datetime
from message_broker import MessageBroker


class EmailService:
    """
    имитация сервиса отправки email.
    вместо реальной отправки письмо выводится в консоль и записывается в лог
    """

    def send_email(self, email: str, subject: str, message: str) -> None:
        print("\n=== ОТПРАВКА EMAIL ===")
        print(f"Кому: {email}")
        print(f"Тема: {subject}")
        print(f"Текст: {message}")
        print("Статус: отправлено")

        with open("sent_notifications.log", "a", encoding="utf-8") as file:
            file.write(
                f"{datetime.now()} | {email} | {subject} | {message}\n"
            )


class NotificationWorker:
    def __init__(self):
        self.broker = MessageBroker()
        self.email_service = EmailService()

    def process_message(self, message: dict) -> None:
        self.email_service.send_email(
            email=message["email"],
            subject=message["subject"],
            message=message["message"]
        )

    def run(self) -> None:
        print("Notification Worker запущен.")
        print("Ожидание сообщений из очереди...")

        while True:
            message = self.broker.consume()

            if message is None:
                print("Очередь пуста. Повторная проверка через 5 секунд.")
                time.sleep(5)
                continue

            print(f"Получено сообщение из очереди: {message}")
            self.process_message(message)


if __name__ == "__main__":
    worker = NotificationWorker()
    worker.run()
