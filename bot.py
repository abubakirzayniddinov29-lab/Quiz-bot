import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)
from dotenv import load_dotenv
from questions import questions, topics, levels, level_scores, developer_levels

load_dotenv()

user_data = {}

def get_developer_level(score):
    for level in reversed(developer_levels):
        if score >= level["min"]:
            return level
    return developer_levels[0]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    if user_id not in user_data:
        user_data[user_id] = {
            "score": 50,
            "current_topic": None,
            "current_level": None,
            "current_question": 0,
            "questions": [],
            "correct_answers": 0,
            "streak": 0
        }
    
    keyboard = [
        [InlineKeyboardButton("🐍 Python", callback_data="topic_python"),
         InlineKeyboardButton("🌐 JavaScript", callback_data="topic_javascript")],
        [InlineKeyboardButton("⚙️ C/C++", callback_data="topic_cpp"),
         InlineKeyboardButton("🧠 Algo", callback_data="topic_algorithms")],
        [InlineKeyboardButton("🗄️ SQL", callback_data="topic_database"),
         InlineKeyboardButton("🌍 Web", callback_data="topic_web")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "💻 CodeQuiz Botga xush kelibsiz!\n\n"
        "Men FAQAT dasturlash bo'yicha savol beradigan botman! 🎯\n\n"
        "🎁 Bonus: Ro'yxatdan o'tganingiz uchun +50 ball!\n\n"
        "Qaysi texnologiyani sinab ko'rasiz? 👇",
        reply_markup=reply_markup
    )

async def play(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("🐍 Python", callback_data="topic_python"),
         InlineKeyboardButton("🌐 JavaScript", callback_data="topic_javascript")],
        [InlineKeyboardButton("⚙️ C/C++", callback_data="topic_cpp"),
         InlineKeyboardButton("🧠 Algo", callback_data="topic_algorithms")],
        [InlineKeyboardButton("🗄️ SQL", callback_data="topic_database"),
         InlineKeyboardButton("🌍 Web", callback_data="topic_web")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text("Qaysi texnologiyani tanlaysiz?", reply_markup=reply_markup)

async def topics_list(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = "📚 Barcha dasturlash mavzulari:\n\n"
    for key, name in topics.items():
        text += f"{name}\n"
    await update.message.reply_text(text)

async def score(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    if user_id not in user_data:
        user_data[user_id] = {"score": 0}
    
    user = user_data[user_id]
    level = get_developer_level(user["score"])
    await update.message.reply_text(
        f"📊 Mening natijam:\n\n"
        f"{level['emoji']} {level['name']}\n"
        f"⭐ Jami ball: {user['score']}"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    help_text = (
        "📖 Qoidalar va buyruqlar:\n\n"
        "/start - Botni ishga tushirish\n"
        "/play - O'yin boshlash\n"
        "/topics - Barcha mavzular\n"
        "/score - Mening natijam\n"
        "/help - Yordam"
    )
    await update.message.reply_text(help_text)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    user_id = update.effective_user.id
    
    if user_id not in user_data:
        user_data[user_id] = {"score": 0}
    
    data = query.data
    
    if data.startswith("topic_"):
        topic = data.split("_")[1]
        user_data[user_id]["current_topic"] = topic
        
        keyboard = [
            [InlineKeyboardButton("🟢 Junior", callback_data="level_junior"),
             InlineKeyboardButton("🟡 Middle", callback_data="level_middle")],
            [InlineKeyboardButton("🔴 Senior", callback_data="level_senior"),
             InlineKeyboardButton("⚫ Expert", callback_data="level_expert")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            f"Qaysi darajani tanlaysiz? ({topics[topic]})",
            reply_markup=reply_markup
        )
    
    elif data.startswith("level_"):
        level = data.split("_")[1]
        user_data[user_id]["current_level"] = level
        user_data[user_id]["current_question"] = 0
        user_data[user_id]["correct_answers"] = 0
        
        topic = user_data[user_id]["current_topic"]
        if topic in questions and level in questions[topic]:
            qs = questions[topic][level]
            random.shuffle(qs)
            user_data[user_id]["questions"] = qs[:5]
            await send_question(query, user_id)
        else:
            await query.edit_message_text("Bu mavzu va daraja uchun savollar hali mavjud emas!")
    
    elif data.startswith("answer_"):
        answer = data.split("_")[1]
        await check_answer(query, user_id, answer)

async def send_question(query, user_id):
    user = user_data[user_id]
    q_idx = user["current_question"]
    q_list = user["questions"]
    
    if q_idx >= len(q_list):
        await finish_game(query, user_id)
        return
    
    q = q_list[q_idx]
    topic = user["current_topic"]
    level = user["current_level"]
    
    keyboard = []
    for opt in q["options"]:
        opt_key = opt.split(")")[0]
        keyboard.append([InlineKeyboardButton(opt, callback_data=f"answer_{opt_key}")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    text = (
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"💻 SAVOL {q_idx + 1}/{len(q_list)} | {topics[topic]} | {levels[level]}\n"
        f"⏱ Vaqt: 25 soniya | ⭐ Ball: {level_scores[level]}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"{q['question']}"
    )
    
    await query.edit_message_text(text, reply_markup=reply_markup)

async def check_answer(query, user_id, answer):
    user = user_data[user_id]
    q_idx = user["current_question"]
    q = user["questions"][q_idx]
    level = user["current_level"]
    
    if answer == q["correct"]:
        points = level_scores[level]
        user["score"] += points
        user["correct_answers"] += 1
        user["streak"] += 1
        
        if user["streak"] >= 5:
            user["score"] += 20
            user["streak"] = 0
            bonus_text = "🔥 Ketma-ket 5 to'g'ri! +20 bonus\n\n"
        else:
            bonus_text = ""
        
        text = (
            f"✅ To'g'ri! +{points} ball 🔥\n\n"
            f"{bonus_text}"
            f"📖 Izoh:\n"
            f"{q['explanation']}\n\n"
            f"💡 Qo'shimcha:\n"
            f"{q['example']}"
        )
    else:
        user["streak"] = 0
        text = (
            f"❌ Noto'g'ri!\n\n"
            f"✅ To'g'ri javob: {q['correct']}\n"
            f"📖 Nima uchun:\n"
            f"{q['explanation']}\n\n"
            f"🔁 Eslab qoling:\n"
            f"Bu mavzuni yana bir bor o'rganing!"
        )
    
    keyboard = [[InlineKeyboardButton("Keyingi savol →", callback_data="next_question")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)

async def next_question(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    user_id = update.effective_user.id
    
    user_data[user_id]["current_question"] += 1
    await send_question(query, user_id)

async def finish_game(query, user_id):
    user = user_data[user_id]
    total = len(user["questions"])
    correct = user["correct_answers"]
    accuracy = (correct / total) * 100 if total > 0 else 0
    level = get_developer_level(user["score"])
    
    if accuracy >= 90:
        feedback = "Keyingi darajaga o'tishga tayyor!"
    elif accuracy >= 70:
        feedback = "Zaif mavzularni takrorla"
    elif accuracy >= 50:
        feedback = "Junior testlardan boshlang'"
    else:
        feedback = "Asoslarni mustahkamlang"
    
    text = (
        f"🏆 O'YIN YAKUNLANDI!\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 {query.from_user.first_name} | {level['emoji']} {level['name']}\n"
        f"✅ To'g'ri: {correct} / {total}\n"
        f"⭐ Jami ball: {user['score']}\n"
        f"📊 Aniqlik: {accuracy:.0f}%\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"💬 {feedback}"
    )
    
    await query.edit_message_text(text)

def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    application = Application.builder().token(token).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("play", play))
    application.add_handler(CommandHandler("topics", topics_list))
    application.add_handler(CommandHandler("score", score))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button, pattern="^(topic_|level_|answer_)"))
    application.add_handler(CallbackQueryHandler(next_question, pattern="^next_question$"))
    
    application.run_polling()

if __name__ == "__main__":
    main()
