import os
import random
from datetime import datetime
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

GERI_BILDIRIM_KANAL_ID = 0
GERI_BILDIRIM_DOSYASI = "geri_bildirimler.txt"
THREAD_ONEKI = "💬 Geri Bildirim"

IKLIM_BILGILERI = {
    "sera": (
        "**Sera Etkisi ve Küresel Isınma:** Karbondioksit (CO₂), metan (CH₄) ve azot oksit "
        "Güneş'ten gelen ısıyı atmosferde tutarak ortalama sıcaklıkları yükseltir. Fosil yakıt "
        "kullanımı bu dengeyi hızla bozar."
    ),
    "etki": (
        "**İklim Değişikliğinin Etkileri:** Artan sıcaklıklar buzulların erimesine, deniz "
        "seviyesinin yükselmesine, kuraklık ve orman yangınları gibi aşırı hava olaylarının "
        "sıklaşmasına, su azlığına ve biyoçeşitlilik kaybına yol açar."
    ),
    "cozum": (
        "**Çözüm ve Uyum:** Güneş ve rüzgâr gibi yenilenebilir enerji, enerji verimliliği, "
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
]


def kayit_ekle(satir: str) -> None:
    with open(GERI_BILDIRIM_DOSYASI, "a", encoding="utf-8") as dosya:
        dosya.write(satir)


@bot.event
async def on_ready():
    print(f"İklimDostu hazır: {bot.user} (ID: {bot.user.id})")


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if isinstance(message.channel, discord.Thread) and message.channel.name.startswith(THREAD_ONEKI):
        if not message.content.startswith("!"):
            zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            kayit_ekle(
                f"[{zaman}] ({message.channel.name}) {message.author} ({message.author.id}): {message.content}\n"
            )
            await message.channel.send(
                f"Teşekkür ederim {message.author.mention} 🌱 Eklediğiniz bu notu da kaydettim. "
                "Başka bir detay paylaşmak isterseniz buradan yazabilirsiniz."
            )
            return

    metin = message.content.lower().strip()
    etiketli = bot.user in message.mentions

    if metin in {"merhaba", "selam", "slm", "merhaba iklimdostu"}:
        await message.channel.send(
            f"Merhaba {message.author.mention}! Hoş geldiniz 🌱 İklim bilgisi ve öneriler için "
            "`!yardim` yazabilirsiniz."
        )
    elif any(k in metin for k in ("teşekkür", "tesekkur", "sağ ol", "sag ol")) and (etiketli or "iklimdostu" in metin):
        await message.channel.send(
            f"Rica ederim {message.author.mention}, duyarlılığınız için asıl ben teşekkür ederim! 🌍✨"
        )
    elif etiketli and not metin.startswith("!"):
        await message.channel.send(
            f"Buyurun {message.author.mention}, sizi dinliyorum 😊 Komutlar için `!yardim`, "
            "öneri veya hata bildirimi için `!geribildirim <mesajınız>` yazabilirsiniz."
        )

    await bot.process_commands(message)


@bot.command(name="yardim")
async def yardim(ctx: commands.Context):
    embed = discord.Embed(
        title="🌱 İklimDostu — Komutlar",
        description="İklim değişikliği hakkında bilgi almak ve görüş paylaşmak için komutlar:",
        color=discord.Color.green(),
    )
    embed.add_field(name="`!iklim <sera|etki|cozum>`", value="Seçilen başlıkta özet veya genel bilgi verir.", inline=False)
    embed.add_field(name="`!oneri`", value="Günlük çevre önerisi paylaşır.", inline=False)
    embed.add_field(name="`!iklimsoru`", value="Kısa iklim sorusu ve cevabını gösterir.", inline=False)
    embed.add_field(name="`!geribildirim <mesaj>`", value="Öneri veya hata için sohbet alt başlığı açar ve kaydeder.", inline=False)
    await ctx.send(embed=embed)


@bot.command(name="iklim")
async def iklim(ctx: commands.Context, konu: str = ""):
    anahtar = konu.lower().strip()
    if anahtar in IKLIM_BILGILERI:
        await ctx.send(f"Memnuniyetle paylaşayım:\n\n{IKLIM_BILGILERI[anahtar]}")
        return

    await ctx.send(
        "İklim değişikliği hakkında temel başlıkları özetledim:\n\n"
        f"• {IKLIM_BILGILERI['sera']}\n"
        f"• {IKLIM_BILGILERI['etki']}\n"
        f"• {IKLIM_BILGILERI['cozum']}\n\n"
        "Detay için: `!iklim sera`, `!iklim etki` veya `!iklim cozum`"
    )


@bot.command(name="oneri")
async def oneri(ctx: commands.Context):
    secim = random.choice(ONERILER)
    await ctx.send(f"♻️ **Sizin İçin Küçük Bir Öneri:** {secim}\nDesteğiniz için teşekkürler!")


@bot.command(name="iklimsoru")
async def iklimsoru(ctx: commands.Context):
    soru = random.choice(SORULAR)
    await ctx.send(
        f"🌍 **Günün İklim Sorusu:** {soru['soru']}\n"
        f"{soru['secenekler']}\n"
        f"*(Doğru Cevap: **{soru['cevap']}** — {soru['aciklama']})*"
    )


@bot.command(name="geribildirim")
async def geribildirim(ctx: commands.Context, *, mesaj: str = ""):
    icerik = mesaj.strip()
    if not icerik:
        await ctx.send(
            f"Merhaba {ctx.author.mention} 😊 Önerinizi veya hata bildiriminizi komutun yanına yazabilir misiniz?\n"
            "Örnek: `!geribildirim Yeni iklim soruları ekleyebilir misiniz?`"
        )
        return

    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sunucu = ctx.guild.name if ctx.guild else "DM"
    kayit_ekle(f"[{zaman}] ({sunucu}) {ctx.author} ({ctx.author.id}): {icerik}\n")

    thread_acildi = False
    if isinstance(ctx.channel, discord.TextChannel):
        try:
            baslik = f"{THREAD_ONEKI} • {ctx.author.display_name}"[:95]
            thread = await ctx.message.create_thread(name=baslik, auto_archive_duration=1440)
            await thread.send(
                f"Merhaba {ctx.author.mention}, geri bildiriminiz için çok teşekkür ederiz! 🌱\n\n"
                f"**Mesajınız:**\n> {icerik}\n\n"
                "Detay veya ek bilgi paylaşmak isterseniz buradan yazabilirsiniz."
            )
            thread_acildi = True
        except discord.Forbidden:
            thread_acildi = False

    if GERI_BILDIRIM_KANAL_ID:
        kanal = bot.get_channel(GERI_BILDIRIM_KANAL_ID)
        if kanal:
            embed = discord.Embed(title="📩 Yeni Geri Bildirim", description=icerik, color=discord.Color.teal())
            embed.add_field(name="Gönderen", value=f"{ctx.author} (`{ctx.author.id}`)", inline=True)
            embed.add_field(name="Sunucu", value=sunucu, inline=True)
            embed.set_footer(text=zaman)
            await kanal.send(embed=embed)

    if thread_acildi:
        await ctx.send(
            f"✅ Çok teşekkürler {ctx.author.mention}! Geri bildiriminiz kaydedildi ve detaylar için "
            "size özel bir sohbet alt başlığı açtım."
        )
    else:
        await ctx.send(f"✅ Değerli geri bildiriminiz için çok teşekkürler {ctx.author.mention}! Mesajınız kaydedildi.")


@bot.event
async def on_command_error(ctx: commands.Context, error: commands.CommandError):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send(f"Üzgünüm {ctx.author.mention}, bu komutu anlayamadım 😊 Komutlar için `!yardim` yazabilirsiniz.")
    else:
        await ctx.send(f"Küçük bir aksaklık oluştu {ctx.author.mention}. Lütfen biraz sonra tekrar deneyin.")


if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN", "BURAYA_BOT_TOKENINI_YAZ")
    if token == "BURAYA_BOT_TOKENINI_YAZ":
        print("Uyarı: Lütfen DISCORD_TOKEN değerini girin.")
    bot.run(token)