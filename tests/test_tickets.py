import unittest
import sys
import uuid
from db import Database
from ticket_service import TicketService

class TestTicketService(unittest.TestCase):
    def setUp(self):
        self.db = Database()
        self.service = TicketService(self.db)

    def test_ticket_size(self):
        email = f"{uuid.uuid4()}@test.ru"

        user_id = self.service.create_user(
            "Тестовый пользователь",
            email
        )

        ticket_id = self.service.create_ticket(
            user_id,
            "Тестовая заявка",
            "Описание тестовой заявки для замера размера"
        )

        ticket = self.service.get_ticket(ticket_id)
        size_bytes = sys.getsizeof(ticket)

        print("\nРазмер одной заявки:", size_bytes, "байт")
        print("≈", round(size_bytes / 1024, 2), "КБ")

        self.assertIsNotNone(ticket)

if __name__ == "__main__":
    unittest.main()
