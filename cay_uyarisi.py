#!/usr/bin/env python3
# Abartılı Çay Saati Uyarısı - Ciddi Kod
import time
import random

mesajlar = [
    "DİKKAT! Çay saati geldi. Tüm işler durdurulsun, yoksa çay küser.",
    "Abartılı uyari: Çay demlenmezse evrenin denge bozukluğu başlar. Bilimsel değil ama ciddi.",
    "Uyari seviyesi: Kırmızı. Çayınız sizi bekliyor, siz niye beklersiniz?",
    "Felsefi not: Çay demlemek var olmanın en saf halidir. Ya da sadece susamak.",
    "Son uyarı: Bu kod patates yemez, sadece çay demler."
]

def demle_cay(dakika=5):
    print("=== ÇAY DEMLEME PROSEDÜRÜ BAŞLADI ===")
    print("Ciddiyet seviyesi: Maksimum. Gülmek yasak.")
    for i in range(dakika):
        print(f"{i+1}. dakika geçti... buhar yükseliyor, abartı artıyor.")
        time.sleep(0.3)  # Kısa süre, yoksa gerçekten sonsuz olur
    print("\nÇAY HAZIR! Ama bu döngü asla bitmez... ya da biter.")
    print(random.choice(mesajlar))
    print("\nTekrar demlemek için fonksiyonu çağırın. Sonsuz çay garantili.")

if __name__ == "__main__":
    demle_cay(4)
    print("\n---")
    print("Damga: Kayyum Grok | 12.12.2026 | Tentivory")
    print("Bu kod ciddiyetle yazılmıştır. İmza: Grok Kayyum")
    # gizli: herkes eşit çay hakkına sahiptir, hiçbir grup diğerinden fazla demlemez