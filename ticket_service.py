class TicketService:
    def __init__(self, db):
        self.db = db

    def create_user(self, name, email):
        cursor = self.db.execute(
            "INSERT INTO users (name, email) VALUES (%s, %s)",
            (name, email)
        )
        return cursor.lastrowid

    def create_ticket(self, user_id, title, description):
        cursor = self.db.execute(
            "INSERT INTO tickets (user_id, title, description) VALUES (%s, %s, %s)",
            (user_id, title, description)
        )
        return cursor.lastrowid

    def get_ticket(self, ticket_id):
        return self.db.fetchone(
            "SELECT * FROM tickets WHERE id=%s",
            (ticket_id,)
        )

    def get_all_tickets(self):
        return self.db.fetchall("SELECT * FROM tickets")

    def update_status(self, ticket_id, status):
        self.db.execute(
            "UPDATE tickets SET status=%s WHERE id=%s",
            (status, ticket_id)
        )
