class NotificationService:
    def notify(self, customer, message):
        print(f"Email enviado para {customer}: {message}")
        # Poderia incluir outros canais (SMS, push) seguindo ISP
