from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from analyze_utils import analyze
import requests

TOKEN = "7983042882:AAFDMyARMJ15To8oFTzEX0HiQo2LpI_XXJo"

# Lệnh /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Xin chào 👋\n"
        "Tôi là bot phân tích crypto.\n"
        "👉 Dùng /price BTCUSDT để xem giá.\n"
        "👉 Dùng /analyze BTCUSDT để phân tích (RSI, EMA, xu hướng)."
    )

# Lệnh /price
async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("⚠️ Vui lòng nhập coin. Ví dụ: /price BTCUSDT")
        return
    symbol = context.args[0].upper()
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    try:
        data = requests.get(url).json()
        await update.message.reply_text(f"💰 Giá {symbol}: {data['price']} USDT")
    except:
        await update.message.reply_text("❌ Không tìm được giá, kiểm tra lại ký hiệu coin.")

# Lệnh /analyze
async def analyze_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("⚠️ Vui lòng nhập coin. Ví dụ: /analyze BTCUSDT")
        return
    symbol = context.args[0].upper()
    try:
        result = analyze(symbol)
        await update.message.reply_text(
            f"📊 Phân tích {result['symbol']}\n"
            f"💰 Giá: {result['price']} USDT\n"
            f"📈 RSI: {result['rsi']}\n"
            f"📉 EMA(20): {result['ema']}\n"
            f"🔮 Dự đoán: {result['signal']}"
        )
    except Exception as e:
        await update.message.reply_text(f"❌ Lỗi khi phân tích: {e}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("price", price))
    app.add_handler(CommandHandler("analyze", analyze_command))

    print("✅ Bot đang chạy...")
    app.run_polling()

if __name__ == "__main__":
    main()


