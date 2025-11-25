import json

class BankSystem:
    def __init__(self):
        with open("database.json") as f:
            self.db = json.load(f)
        self.awaiting_pin = False
        self.pending_transfer = None

    def save(self):
        with open("database.json", "w") as f:
            json.dump(self.db, f, indent=4)

    def process(self, text):
        if "balance" in text:
            return f"Your balance is {self.db['balance']} rupees."

        if "transfer" in text:
            words = text.split()
            amount = next((int(w) for w in words if w.isdigit()), None)
            user = words[-1]
            if amount and user:
                self.pending_transfer = (amount, user)
                self.awaiting_pin = True
                return "Please confirm by saying your voice PIN."

        if self.awaiting_pin:
            if text == self.db["voice_pin"]:
                amount, user = self.pending_transfer
                if self.db["balance"] >= amount:
                    self.db["balance"] -= amount
                    self.db["users"][user] = self.db["users"].get(user, 0) + amount
                    self.save()
                    self.awaiting_pin = False
                    return f"Transferring {amount} rupees to {user}."
                else:
                    return "Transaction failed. Insufficient balance."

            return "Incorrect PIN. Try again."

        return "I did not understand that. Please say it again."
