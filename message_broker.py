import json
from pathlib import Path
from typing import Optional, Dict, Any


class MessageBroker:
    """
    Учебная имитация брокера сообщений
     
    """

    def __init__(self, queue_file: str = "notifications_queue.json"):
        self.queue_file = Path(queue_file)
        if not self.queue_file.exists():
            self._save_queue([])

    def publish(self, message: Dict[str, Any]) -> None:
        queue = self._load_queue()
        queue.append(message)
        self._save_queue(queue)

    def consume(self) -> Optional[Dict[str, Any]]:
        queue = self._load_queue()

        if not queue:
            return None

        message = queue.pop(0)
        self._save_queue(queue)
        return message

    def _load_queue(self) -> list:
        with self.queue_file.open("r", encoding="utf-8") as file:
            return json.load(file)

    def _save_queue(self, queue: list) -> None:
        with self.queue_file.open("w", encoding="utf-8") as file:
            json.dump(queue, file, ensure_ascii=False, indent=4)
