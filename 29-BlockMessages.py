"""
0850 ile başlayan numaralardan gelen mesajları engelleme uygulaması
"""

import re
from datetime import datetime


class MessageBlocker:
    """Belirli numara öneklerinden gelen mesajları engelleyen sınıf."""

    def __init__(self):
        self.blocked_prefixes = ["0850"]
        self.messages = []          # Tüm mesajlar (engellenenler dahil)
        self.blocked_messages = []  # Sadece engellenen mesajlar

    def add_blocked_prefix(self, prefix: str):
        """Engellenecek numara öneki ekle."""
        prefix = prefix.strip()
        if prefix not in self.blocked_prefixes:
            self.blocked_prefixes.append(prefix)
            print(f"'{prefix}' öneki engelleme listesine eklendi.")
        else:
            print(f"'{prefix}' zaten engelleme listesinde.")

    def remove_blocked_prefix(self, prefix: str):
        """Engellenecek numara önekini kaldır."""
        if prefix in self.blocked_prefixes:
            self.blocked_prefixes.remove(prefix)
            print(f"'{prefix}' öneki engelleme listesinden kaldırıldı.")
        else:
            print(f"'{prefix}' engelleme listesinde bulunamadı.")

    def is_blocked(self, phone_number: str) -> bool:
        """Verilen numaranın engellenip engellenmediğini kontrol et."""
        cleaned = re.sub(r"[\s\-\(\)]", "", phone_number)
        for prefix in self.blocked_prefixes:
            if cleaned.startswith(prefix):
                return True
        return False

    def receive_message(self, phone_number: str, content: str) -> dict:
        """Gelen mesajı işle; engelleniyorsa reddet."""
        message = {
            "from": phone_number,
            "content": content,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "blocked": self.is_blocked(phone_number),
        }
        self.messages.append(message)

        if message["blocked"]:
            self.blocked_messages.append(message)
            print(f"[ENGELLENDI] {phone_number} numarasından gelen mesaj engellendi.")
        else:
            print(f"[ALINDI] {phone_number}: {content}")

        return message

    def show_inbox(self):
        """Engellenmemiş (gelen kutusu) mesajları göster."""
        inbox = [m for m in self.messages if not m["blocked"]]
        print("\n===== GELEN KUTUSU =====")
        if not inbox:
            print("Gelen kutunuz boş.")
        for msg in inbox:
            print(f"[{msg['timestamp']}] {msg['from']}: {msg['content']}")
        print(f"Toplam {len(inbox)} mesaj.\n")

    def show_blocked(self):
        """Engellenen mesajları göster."""
        print("\n===== ENGELLENEN MESAJLAR =====")
        if not self.blocked_messages:
            print("Engellenen mesaj yok.")
        for msg in self.blocked_messages:
            print(f"[{msg['timestamp']}] {msg['from']}: {msg['content']}")
        print(f"Toplam {len(self.blocked_messages)} mesaj engellendi.\n")

    def show_blocked_prefixes(self):
        """Engelleme listesindeki önekleri göster."""
        print("\n===== ENGELLENMİŞ ÖNEKLER =====")
        for prefix in self.blocked_prefixes:
            print(f"  - {prefix}...")
        print()


# ──────────────────────────────────────────────
# Demo / Test
# ──────────────────────────────────────────────
def main():
    blocker = MessageBlocker()

    print("=" * 50)
    print("  0850 MESAJ ENGELLEME UYGULAMASI")
    print("=" * 50)

    blocker.show_blocked_prefixes()

    # Simüle edilmiş mesajlar
    test_messages = [
        ("0850 123 45 67", "Tebrikler! Ödül kazandınız, hemen arayın!"),
        ("0532 111 22 33", "Yarın buluşalım mı?"),
        ("08503334455",    "Kampanya fırsatını kaçırmayın!"),
        ("0212 555 66 77", "Randevunuzu hatırlatırız."),
        ("0850-999-88-77", "Kredi başvurunuz onaylandı."),
        ("0533 444 55 66", "Görüşürüz!"),
        ("0850 000 11 22", "Ücretsiz hediye için tıklayın."),
    ]

    print("Mesajlar alınıyor...\n")
    for number, content in test_messages:
        blocker.receive_message(number, content)

    blocker.show_inbox()
    blocker.show_blocked()

    # Yeni önek ekleme örneği
    print("--- 0212 öneki engelleme listesine ekleniyor ---")
    blocker.add_blocked_prefix("0212")
    blocker.show_blocked_prefixes()

    # Önek kaldırma örneği
    print("--- 0212 öneki engelleme listesinden kaldırılıyor ---")
    blocker.remove_blocked_prefix("0212")
    blocker.show_blocked_prefixes()


if __name__ == "__main__":
    main()
