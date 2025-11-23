import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Loglama
logging.basicConfig(level=logging.INFO)

# SENİN KANALIN - BURAYI DEĞİŞTİR
SENIN_KANALIN = "@epicseries7"  # Kanalının @ismi

# SENİN FİLMLERİN - BURAYI KENDİ FİLM LİNKİLERİNLE DOLDUR
FILM_LINKLERI = {
    "Taze Gosulan Filmlerimiz": [
        {"isim": "SNOWPİERCER-Kar Küreyici Türkçe Dublaj (Epic Series)", "link": "https://t.me/epicseries7/3"},
        {"isim": "Lou 2022 (Epic Series)", "link": "https://t.me/epicseries7/4"},
        {"isim": "28 Weeks Later (Epic Series)", "link": "https://t.me/epicseries7/5"}
    ],
    "Gorkunc filmler": [
        {"isim": "Mezarına Tüküreceğim 1", "link": "https://t.me/epicseries7/8"},
        {"isim": "Timsah_Nehrin_disleri", "link": "https://t.me/epicseries7/9"},

    ],
    "IMDB Yokary Filmler hazir (tayyn dal)": [
        {"isim": "The Shawshank Redemption", "link": "https://t.me/senin_film_kanalin/7"},
        {"isim": "The Godfather", "link": "https://t.me/senin_film_kanalin/8"},
        {"isim": "The Dark Knight", "link": "https://t.me/senin_film_kanalin/9"}
    ],
    "Ogurluk temada filmler (hazir tayyn dal)": [
        {"isim": "Heat", "link": "https://t.me/senin_film_kanalin/10"},
        {"isim": "Ocean's Eleven", "link": "https://t.me/senin_film_kanalin/11"},
        {"isim": "The Town", "link": "https://t.me/senin_film_kanalin/12"}
    ]
}


class FilmBot:
    def __init__(self, token):
        self.application = Application.builder().token(token).build()
        self.setup_handlers()

    def setup_handlers(self):
        self.application.add_handler(CommandHandler("start", self.start))
        self.application.add_handler(CallbackQueryHandler(self.kategori_sec, pattern='kategori_'))
        self.application.add_handler(CallbackQueryHandler(self.film_sec, pattern='film_'))

    async def kanal_kontrol(self, user_id, context):
        """Kullanıcı kanala üye mi?"""
        try:
            member = await context.bot.get_chat_member(SENIN_KANALIN, user_id)
            return member.status not in ['left', 'kicked']
        except:
            return False

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user

        # Kanal kontrolü
        if not await self.kanal_kontrol(user.id, context):
            await self.kanal_katil_ekrani(update, context)
        else:
            await self.ana_menu(update, context)

    async def kanal_katil_ekrani(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Kanal katılma ekranı"""
        keyboard = [
            [InlineKeyboardButton("✅ KANALA Gosulmak", url=f"https://t.me/{SENIN_KANALIN[1:]}")],
            [InlineKeyboardButton("🔍 kanala gosulanymy KONTROL ET", callback_data="kontrol")]
        ]

        text = f"""
🎬 **FİLM BOTUNA HOŞ GELDİN!**

📢 **Boty ulanmak ucin shu kanallara gosulun:**
👉 {SENIN_KANALIN}
✅ **Kabir filmler boda gic gosulyar shonun ucin kanalda activ bolun**
✅ **kanala gosul butonuna basyn**
✅ **We kanala gosuldum butonuna basyn**
🎁 **Filimleri seretmane basla!**
        """

        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

    async def kontrol(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Kontrol butonu"""
        query = update.callback_query
        await query.answer()

        if await self.kanal_kontrol(query.from_user.id, context):
            await query.edit_message_text("✅ **Kanallara gosuldunuz!**")
            await self.ana_menu_from_query(query, context)
        else:
            await query.edit_message_text(
                "❌ **HEMME KANALLARA GOSULMADYNYZ!**\n\nKANALLARA GIRIN WE TAZEDEN BARLAN.",
                reply_markup=InlineKeyboardMarkup([[
                    InlineKeyboardButton("🔍 TAZEDEN BARLA", callback_data="kontrol")
                ]])
            )

    async def ana_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Ana menü"""
        text = """
🎬 **Esasy Menu**

👇 **HAYSY KATEGORIYADA FILM GOZLEYARSINIZ?**

• 🆕 TAZE GOSULANLAR
• 👻 GORKUNC FILMLER  
• ⭐ IMDB YOKARY FİLMLER
• 🎭 OGURLUK TEMASYNDA FILMLER

🎯 **HEMME FILMLER BIZIN KANALYMYZDAN!**
        """

        keyboard = [
            [InlineKeyboardButton("🆕 TAZE GOSULANLAR", callback_data="kategori_0")],
            [InlineKeyboardButton("👻 GORKUNC FILMLER", callback_data="kategori_1")],
            [InlineKeyboardButton("⭐ IMDB YOKARY FİLMLER", callback_data="kategori_2")],
            [InlineKeyboardButton("🎭 OGURLUK TEMASYNDA FILMLER", callback_data="kategori_3")],
        ]

        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

    async def ana_menu_from_query(self, query, context):
        """Query'den ana menü"""
        text = """
🎬 **FİLM BOTY ESASY MENU**

👇 **HAYSY KATEGORIYADA FILM GOZLEYARSINIZ?**

• 🆕 TAZE GOSULANLAR
• 👻 GORKUNC FILMLER  
• ⭐ IMDB YOKARY FİLMLER
• 🎭 OGURLUK TEMASYNDA FILMLER

🎯 **HEMME FILMLER BIZIN KANALYMYZDAN!**
        """

        keyboard = [
            [InlineKeyboardButton("🆕 TAZE GOSULANLAR", callback_data="kategori_0")],
            [InlineKeyboardButton("👻 GORKUNC FILMLER ", callback_data="kategori_1")],
            [InlineKeyboardButton("⭐ IMDB YOKARY FİLMLER", callback_data="kategori_2")],
            [InlineKeyboardButton("🎭 OGURLUK TEMASYNDA FILMLER", callback_data="kategori_3")],
        ]

        await query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

    async def kategori_sec(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Kategori seçimi"""
        query = update.callback_query
        await query.answer()

        kategori_id = int(query.data.split('_')[1])
        kategori_isim = list(FILM_LINKLERI.keys())[kategori_id]
        filmler = FILM_LINKLERI[kategori_isim]

        # Film butonlarını oluştur
        keyboard = []
        for i, film in enumerate(filmler):
            keyboard.append([InlineKeyboardButton(
                f"🎬 {film['isim']}",
                url=film['link']  # DOĞRUDAN LİNK!
            )])

        keyboard.append([InlineKeyboardButton("🔙 Esasy menu", callback_data="ana_menu")])

        text = f"""
📂 **{kategori_isim.upper()}**

🎯 **Umumy {len(filmler)} film:**

👇 **Haysyny seretmek islesen ustune bas:**
        """

        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

    async def film_sec(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Film seçimi - Burada sadece link gönderiyoruz"""
        query = update.callback_query
        await query.answer()

        # Film linki callback_data'da geliyor
        film_link = query.data.replace('film_', '')

        # Direkt linki gönder
        await query.message.reply_text(f"🎬 **filimi seretmek ucin ustune bas:**\n{film_link}")


# Özel handler'lar
async def kontrol_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    bot = context.application.handlers[0][0].callback.__self__

    if await bot.kanal_kontrol(query.from_user.id, context):
        await query.edit_message_text("✅ **Kanala girdiniz!**")
        await bot.ana_menu_from_query(query, context)
    else:
        await query.edit_message_text(
            "❌ **Siz kanala gosulmadynyz!**\n\nHemme kanallara girip tazeden synansyn.",
            reply_markup=InlineKeyboardMarkup([[
                InlineKeyboardButton("🔍 Tazeden synanysmak", callback_data="kontrol")
            ]])
        )


async def ana_menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    bot = context.application.handlers[0][0].callback.__self__
    await bot.ana_menu_from_query(query, context)


# Botu başlat
if __name__ == "__main__":
    # TOKEN'ını buraya yaz
    TOKEN = "8579927080:AAFIOeA24VraUnyo0ciPffK7-goaUWFFSI4"

    print("🎬 Film Bot başlatylyar...")
    print(f"📢 Kanal: {SENIN_KANALIN}")
    print("🎯 Ukyplar: Kanal kontrol + Direkt film linkleri")

    bot = FilmBot(TOKEN)

    # Özel handler'ları ekle
    bot.application.add_handler(CallbackQueryHandler(kontrol_handler, pattern='kontrol'))
    bot.application.add_handler(CallbackQueryHandler(ana_menu_handler, pattern='ana_menu'))

    bot.application.run_polling()