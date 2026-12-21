import random
from datetime import datetime

GERI_BILDIRIM_DOSYASI = "geri_bildirimler.txt"

IKLIM_BILGILERI = {
    "sera": (
        "Sera Etkisi ve Küresel Isınma: Karbondioksit (CO₂), metan (CH₄) ve azot oksit "
        "Güneş'ten gelen ısıyı atmosferde tutarak ortalama sıcaklıkları yükseltir. "
        "Fosil yakıt kullanımı bu dengeyi hızla bozar."
    ),
    "etki": (
        "İklim Değişikliğinin Etkileri: Artan sıcaklıklar buzulların erimesine, deniz "
        "seviyesinin yükselmesine, kuraklık ve orman yangınları gibi aşırı hava olaylarının "
        "sıklaşmasına, su azlığına ve biyoçeşitlilik kaybına yol açar."
    ),
    "cozum": (
        "Çözüm ve Uyum: Güneş ve rüzgâr gibi yenilenebilir enerji, enerji verimliliği, "
        "toplu taşıma, ormanların korunması ve gıda israfını azaltmak emisyonları düşürür."
    ),
}

ONERILER = [
    "Kısa mesafelerde yürüyüşü veya bisikleti tercih edebilir, toplu taşımayı kullanabilirsiniz.",
    "Kullanmadığınız ışıkları ve prizdeki cihazları kapatarak enerji tasarrufu sağlayabilirsiniz.",
    "Tek kullanımlık plastik yerine matara ve bez çanta kullanabilirsiniz.",
    "İhtiyacınız kadar gıda alarak ve artan yemekleri değerlendirerek israfı önleyebilirsiniz.",
    "Kâğıt, cam, plastik ve metal atıkları ayrı biriktirerek geri dönüşüme destek olabilirsiniz.",
    "Diş fırçalarken musluğu kapalı tutarak su tasarrufu sağlayabilirsiniz.",
]

SORULAR = [
    {
        "soru": "Atmosferde en yaygın insan kaynaklı sera gazı hangisidir?",
        "secenekler": "A) Karbondioksit (CO₂)  |  B) Argon (Ar)  |  C) Neon (Ne)",
        "cevap": "A",
        "aciklama": "Fosil yakıtların yanması ve ormansızlaşma nedeniyle CO₂ öne çıkar.",
    },
    {
        "soru": "Aşağıdakilerden hangisi yenilenebilir enerji kaynağıdır?",
        "secenekler": "A) Kömür  |  B) Rüzgâr enerjisi  |  C) Petrol",
        "cevap": "B",
        "aciklama": "Rüzgâr ve güneş doğada kendini yenileyebilen düşük emisyonlu kaynaklardır.",
    },
    {
        "soru": "Evde enerji tüketimini azaltmanın yollarından biri nedir?",
        "secenekler": "A) Gereksiz ışıkları kapatmak  |  B) Musluğu açık bırakmak  |  C) Tek kullanımlık plastik artırmak",
        "cevap": "A",
        "aciklama": "Kullanılmayan ışıkları ve cihazları kapatmak elektrik tüketimini düşürür.",
    },
]


def geri_bildirim_kaydet(mesaj: str) -> None:
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(GERI_BILDIRIM_DOSYASI, "a", encoding="utf-8") as dosya:
        dosya.write(f"[{zaman}] {mesaj}\n")


def yardim_yazdir() -> None:
    print("\n=== İklimDostu Komutları ===")
    print("!iklim <sera|etki|cozum>  -> İklim değişikliği hakkında bilgi verir")
    print("!oneri                    -> Günlük çevre önerisi paylaşır")
    print("!iklimsoru                -> İklim sorusu sorar ve cevabı kontrol eder")
    print("!geribildirim <mesaj>     -> Görüş veya önerinizi dosyaya kaydeder")
    print("!cikis                    -> Uygulamadan çıkar\n")


def iklim_yazdir(konu: str) -> None:
    anahtar = konu.lower().strip()
    if anahtar in IKLIM_BILGILERI:
        print(f"\n{IKLIM_BILGILERI[anahtar]}\n")
        return

    print("\nİklim değişikliği hakkında temel başlıklar:")
    for baslik, aciklama in IKLIM_BILGILERI.items():
        print(f"- ({baslik}) {aciklama}")
    print("\nTek bir başlık için: !iklim sera, !iklim etki veya !iklim cozum\n")


def oneri_yazdir() -> None:
    secim = random.choice(ONERILER)
    print(f"\nÖneri: {secim}\n")


def soru_sor() -> None:
    soru = random.choice(SORULAR)
    print(f"\nSoru: {soru['soru']}")
    print(soru["secenekler"])
    cevap = input("Cevabınız (A/B/C): ").strip().upper()

    if cevap == soru["cevap"]:
        print(f"Doğru! {soru['aciklama']}\n")
    else:
        print(f"Yanıtınız kaydedildi. Doğru cevap: {soru['cevap']} — {soru['aciklama']}\n")


def komut_isle(satir: str) -> bool:
    metin = satir.strip()
    if not metin:
        return True

    kucuk = metin.lower()

    if kucuk == "!cikis":
        print("Görüşmek üzere!")
        return False

    if kucuk in {"merhaba", "selam", "slm", "merhaba iklimdostu"}:
        print("Merhaba! Hoş geldiniz. Komutlar için !yardim yazabilirsiniz.")
        return True

    if kucuk == "!yardim":
        yardim_yazdir()
        return True

    if kucuk == "!oneri":
        oneri_yazdir()
        return True

    if kucuk == "!iklimsoru":
        soru_sor()
        return True

    if kucuk.startswith("!iklim"):
        parcalar = metin.split(maxsplit=1)
        konu = parcalar[1] if len(parcalar) > 1 else ""
        iklim_yazdir(konu)
        return True

    if kucuk.startswith("!geribildirim"):
        parcalar = metin.split(maxsplit=1)
        mesaj = parcalar[1].strip() if len(parcalar) > 1 else ""
        if not mesaj:
            print("Lütfen bir mesaj yazın. Örnek: !geribildirim Yeni sorular ekleyebilir misiniz?")
            return True

        geri_bildirim_kaydet(mesaj)
        print("Teşekkürler! Geri bildiriminiz geri_bildirimler.txt dosyasına kaydedildi.")
        return True

    print("Bu komutu anlayamadım. Komutlar için !yardim yazabilirsiniz.")
    return True


def main() -> None:
    print("İklimDostu başlatıldı (token gerektirmez). Komutlar için !yardim yazın.")
    while True:
        try:
            girdi = input("> ")
        except (KeyboardInterrupt, EOFError):
            print("\nÇıkış yapıldı.")
            break

        if not komut_isle(girdi):
            break


if __name__ == "__main__":
    main()
