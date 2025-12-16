import logging
from abc import ABC, abstractmethod

# ================== KONFIGURASI LOGGING ==================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

LOGGER = logging.getLogger("checkout")


# ================== MODEL ==================
class Order:
    def __init__(self, customer_name: str, total_price: float):
        self.customer_name = customer_name
        self.total_price = total_price
        self.status = "pending"


# ================== ABSTRAKSI ==================
class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, order: Order) -> bool:
        pass


class INotificationService(ABC):
    @abstractmethod
    def send(self, order: Order):
        pass


# ================== IMPLEMENTASI PAYMENT ==================
class CreditCardProcessor(IPaymentProcessor):
    def process(self, order: Order) -> bool:
        LOGGER.info("Memproses pembayaran dengan Kartu Kredit")
        return True


class QrisProcessor(IPaymentProcessor):
    def process(self, order: Order) -> bool:
        LOGGER.info("Memproses pembayaran dengan QRIS")
        return True


# ================== IMPLEMENTASI NOTIFIKASI ==================
class EmailNotifier(INotificationService):
    def send(self, order: Order):
        LOGGER.info(f"Mengirim email ke {order.customer_name}")


# ================== ORCHESTRATOR ==================
class CheckoutService:
    def __init__(
        self,
        payment_processor: IPaymentProcessor,
        notifier: INotificationService
    ):
        self.payment_processor = payment_processor
        self.notifier = notifier

    def run_checkout(self, order: Order) -> bool:
        LOGGER.info(
            f"Memulai checkout untuk {order.customer_name} "
            f"dengan total {order.total_price}"
        )

        payment_success = self.payment_processor.process(order)

        if payment_success:
            order.status = "paid"
            self.notifier.send(order)
            LOGGER.info("Checkout berhasil, status PAID")
            return True
        else:
            LOGGER.error("Checkout gagal")
            return False


# ================== MAIN PROGRAM ==================
if __name__ == "__main__":

    email_service = EmailNotifier()

    # ===== Skenario 1: Credit Card =====
    print("\n--- Skenario 1: Credit Card ---")
    order1 = Order("Andi", 500000)
    cc_payment = CreditCardProcessor()

    checkout_cc = CheckoutService(
        payment_processor=cc_payment,
        notifier=email_service
    )

    checkout_cc.run_checkout(order1)
    print("Status Order:", order1.status)

    # ===== Skenario 2: QRIS (Pembuktian OCP) =====
    print("\n--- Skenario 2: QRIS ---")
    order2 = Order("Budi", 100000)
    qris_payment = QrisProcessor()

    checkout_qris = CheckoutService(
        payment_processor=qris_payment,
        notifier=email_service
    )

    checkout_qris.run_checkout(order2)
    print("Status Order:", order2.status)
