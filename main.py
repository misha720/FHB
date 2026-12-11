import asyncio
import json
import os
import uuid
from typing import Optional, Set, Dict, List, Union, Tuple
from datetime import datetime, timedelta

from aiogram import Bot, Dispatcher, Router, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import (
    Message,
    CallbackQuery,
    FSInputFile,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from loguru import logger

# ========== Конфигурация ==========
#BOT_TOKEN = "9064284765:AAGXZSWdY-tyhGmHjQvD17BpW8BtY1NYuJo" # prod
BOT_TOKEN = "9161808398:AAEK0zJa1fK6aUYBMoRuuJgJuCJX1gZq-K4" # test
POSTS_FILE = "delayed_sending.json"
DB_FILE = "database.json"
TMP_DIR = "tmp_broadcast"   # сюда скачиваются фото для /notification

MAIN_ADMIN_ID: int = 1020432840          # замените на свой Telegram ID
ADMIN_IDS: Set[int] = {MAIN_ADMIN_ID}   # для проверок доступа

# Лимит Telegram на скачивание ботом
MAX_DOWNLOAD_BYTES = 20 * 1024 * 1024

users_db: Dict[int, dict] = {}

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode='HTML'))
dp = Dispatcher(storage=MemoryStorage())
router = Router()
dp.include_router(router)


# ========== Реестр инлайн-кнопок ==========
BUTTONS: Dict[str, InlineKeyboardMarkup] = {
    "come_fucksecret": InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Перейти в бота", url="https://t.me/FackSecret_bot")]
        ]
    ),
    "inl_start_2": InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Наш канал", callback_data="inl_start_2")]
        ]
    ),
    "come_my_profile": InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Мой профиль", callback_data="come_my_profile")]
        ]
    ),
    "get_survey": InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Пройти опрос", callback_data="get_survey")]
        ]
    ),
}


def get_keyboard(inline_name: Optional[str]) -> Optional[InlineKeyboardMarkup]:
    if not inline_name:
        return None
    kb = BUTTONS.get(inline_name)
    if kb is None:
        logger.warning(f"Неизвестная кнопка: {inline_name!r} — без клавиатуры.")
    return kb


# ========== FSM ==========
class NotificationStates(StatesGroup):
    waiting_photo = State()
    waiting_text = State()
    waiting_inline = State()

class Survey(StatesGroup): # Опрос
    survey_1 = State()
    survey_2 = State()
    survey_3 = State()
    survey_4 = State()
    survey_5 = State()
    survey_6 = State()
    survey_7 = State()
    survey_8 = State()
    survey_9 = State()
    survey_10 = State()
    survey_11 = State()
    survey_12 = State()
    survey_13 = State()
    survey_14 = State()
    survey_15 = State()
    survey_16 = State()


# ========== Хендлеры кнопок ==========
@router.callback_query(F.data == "come_my_profile")
async def come_my_profile(call: CallbackQuery): # Ссылка на мой профиль
    await call.answer()

    btn_profile = InlineKeyboardButton(text='Написать мне', url="https://t.me/l_whiter_l")
    inline_kb = InlineKeyboardMarkup(
        inline_keyboard=[[btn_profile]])

    await bot.send_photo(
        chat_id=call.from_user.id,
        photo=types.FSInputFile("profile.jpg"),
        caption="Я - Михаил Вялов, тренер с большим опытом. И, поверь, я знаю, как тебе помочь. Пиши мне в ЛС: я проведу бесплатную консультацию и расскажу:\n\n - Твои ошибки в питании\n - Что поменять уже сейчас?\n - Расскажу, через сколько ты реально достигнешь результата. Обещаю: ответ удивит ✨",
        reply_markup=inline_kb,
    )
    logger.info("Отправлена ссылка на Ваш профиль - " + str(call.from_user.id))

@router.callback_query(F.data == "inl_start_2")
async def inl_start_2(call: CallbackQuery): # 30 причин почему не получается похудеть
    await call.answer()
    logger.info("Пользователь " + str(call.from_user.id) + " нажал 'inl_start_2'")

    btn_come_profile = InlineKeyboardButton(text='Бесплатная консультация', callback_data="come_my_profile")
    inline_kb = InlineKeyboardMarkup(
        inline_keyboard=[[btn_come_profile]])

    await call.message.answer(
        text="Отлично. Давай разберёмся с частыми ошибками при похудении — именно их чаще всего упускают в своём подходе.\n\nПосле этого видео ты будешь на «ты» с похудением - ...",
        reply_markup=inline_kb)



# ========== Опрос ==========
@router.callback_query(F.data == "get_survey")
async def get_survey(call: CallbackQuery, state: FSMContext):
    await call.answer()
    logger.info("Пользователь " + str(call.from_user.id) + " нажал 'get_survey'")
    await state.set_state(Survey.survey_1)

    await call.message.answer(
        text="Я спрошу у тебя несколько моментов, составлю анкету и проконсультирую что можно улучшить\n\n<b>Вопрос 1:</b>\nКакая у тебя цель: набор мышечной массы, похудение, поддержание или реструктуризация?")

# - - - Шаг 2 - - -
@dp.message(Survey.survey_1)
async def survey_1(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 1 - " + str(message.text))

    await state.update_data(survey_1=message.text)
    await state.set_state(Survey.survey_2)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 2:</b>\nСколько дней в неделю ты тренируешься? ")

# - - - Шаг 3 - - -
@dp.message(Survey.survey_2)
async def survey_2(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 2 - " + str(message.text))

    await state.update_data(survey_2=message.text)
    await state.set_state(Survey.survey_3)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 3:</b>\nУделяешь ли ты внимание кардио? Если да, так как часто")

# - - - Шаг 4 - - -
@dp.message(Survey.survey_3)
async def survey_3(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 3 - " + str(message.text))

    await state.update_data(survey_3=message.text)
    await state.set_state(Survey.survey_4)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 4:</b>\nУделяешь ли ты внимание кардио? Если да, так как часто")

# - - - Шаг 5 - - -
@dp.message(Survey.survey_4)
async def survey_4(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 4 - " + str(message.text))

    await state.update_data(survey_4=message.text)
    await state.set_state(Survey.survey_5)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 5:</b>\nКакая у тебя активность? Выбери цифру, под которой узнаешь себя:\n1 - Я большую часть времени сижу, мало двигаюсь.\n2 - Слегка активен. Частенько выхожу на улицу, но ненадолго.\n3 - Я тренируюсь 3–4 раза в неделю.\n4 - Я тренируюсь каждый день (интенсивно).\n5 - У меня тяжёлая физическая работа или спорт дважды в день.")

# - - - Шаг 6 - - -
@dp.message(Survey.survey_5)
async def survey_5(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 5 - " + str(message.text))

    await state.update_data(survey_5=message.text)
    await state.set_state(Survey.survey_6)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 6:</b>\nКак часто у тебя бывают чит-милы?")

# - - - Шаг 7 - - -
@dp.message(Survey.survey_6)
async def survey_6(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 6 - " + str(message.text))

    await state.update_data(survey_6=message.text)
    await state.set_state(Survey.survey_7)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 7:</b>\nВедёшь ли ты дневник тренировок? Записываешь ли вес, подходы и повторения?")

# - - - Шаг 8 - - -
@dp.message(Survey.survey_7)
async def survey_7(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 7 - " + str(message.text))

    await state.update_data(survey_7=message.text)
    await state.set_state(Survey.survey_8)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 8:</b>\nПробовал ли ты тренироваться с тренером? Если да, расскажи про свой опыт: к чему это привело, чего ты достиг.")

# - - - Шаг 9 - - -
@dp.message(Survey.survey_8)
async def survey_8(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 8 - " + str(message.text))

    await state.update_data(survey_8=message.text)
    await state.set_state(Survey.survey_9)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 9:</b>\nСчитаешь ли ты, что у тебя стрессовый образ жизни (например, из-за работы)?")

# - - - Шаг 10 - - -
@dp.message(Survey.survey_9)
async def survey_9(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 9 - " + str(message.text))

    await state.update_data(survey_9=message.text)
    await state.set_state(Survey.survey_10)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 10:</b>\nСчитаешь ли ты, что у тебя стрессовый образ жизни (например, из-за работы)?")

# - - - Шаг 11 - - -
@dp.message(Survey.survey_10)
async def survey_10(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 10 - " + str(message.text))

    await state.update_data(survey_10=message.text)
    await state.set_state(Survey.survey_11)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 11:</b>\nЕсть ли у тебя сейчас какая-нибудь диета? Если да — какая?")

# - - - Шаг 12 - - -
@dp.message(Survey.survey_11)
async def survey_11(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 11 - " + str(message.text))

    await state.update_data(survey_11=message.text)
    await state.set_state(Survey.survey_12)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 12:</b>\nКак ты питаешься: считаешь калории, ешь интуитивно или не контролируешь рацион?")

# - - - Шаг 13 - - -
@dp.message(Survey.survey_12)
async def survey_12(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 12 - " + str(message.text))

    await state.update_data(survey_12=message.text)
    await state.set_state(Survey.survey_13)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 13:</b>\nСколько часов в среднем ты спишь в сутки?")

# - - - Шаг 14 - - -
@dp.message(Survey.survey_13)
async def survey_13(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 13 - " + str(message.text))

    await state.update_data(survey_13=message.text)
    await state.set_state(Survey.survey_14)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 14:</b>\nЧто ты пробовал, чтобы улучшить результат? Например, диету, тренировочный план или что-то ещё.")

# - - - Шаг 15 - - -
@dp.message(Survey.survey_14)
async def survey_14(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 14 - " + str(message.text))

    await state.update_data(survey_14=message.text)
    await state.set_state(Survey.survey_15)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 15:</b>\nНапиши своё имя")

# - - - Шаг 16 - - -
@dp.message(Survey.survey_15)
async def survey_15(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 15 - " + str(message.text))

    await state.update_data(survey_15=message.text)
    await state.set_state(Survey.survey_16)
    await bot.send_message(message.from_user.id,
        text="<b>Вопрос 16:</b>\nНапиши свою дату рождения")

# - - - Шаг 16 - - -
@dp.message(Survey.survey_16)
async def survey_16(message: types.Message, state: FSMContext):
    logger.info("Пользователь " + str(message.from_user.id) + " | Вопрос 16 - " + str(message.text))

    await state.update_data(survey_16=message.text)
    data = await state.get_data()

    # Сборка данных анкеты в список и отпрвка админу
    send_dict_survey = {
        "name":data['survey_15'],
        "age": data['survey_16'],
        "step1": data['survey_1'],
        "step2": data['survey_2'],
        "step3": data['survey_3'],
        "step4": data['survey_4'],
        "step5": data['survey_5'],
        "step6": data['survey_6'],
        "step7": data['survey_7'],
        "step8": data['survey_8'],
        "step9": data['survey_9'],
        "step10": data['survey_10'],
        "step11": data['survey_11'],
        "step12": data['survey_12'],
        "step13": data['survey_13'],
        "step14": data['survey_14'],
    }

    # Отправка админу
    await bot.send_message(MAIN_ADMIN_ID,
        text=f'''Пользователь {message.from_user.id} отправил анкету:
-------------------------------
Имя: {send_dict_survey['name']}
Дата рождения: {send_dict_survey['age']}
-------------------------------
Вопрос 1: {send_dict_survey['step1']}
Вопрос 2: {send_dict_survey['step2']}
Вопрос 3: {send_dict_survey['step3']}
Вопрос 4: {send_dict_survey['step4']}
Вопрос 5: {send_dict_survey['step5']}
Вопрос 6: {send_dict_survey['step6']}
Вопрос 7: {send_dict_survey['step7']}
Вопрос 8: {send_dict_survey['step8']}
Вопрос 9: {send_dict_survey['step9']}
Вопрос 10: {send_dict_survey['step10']}
Вопрос 11: {send_dict_survey['step11']}
Вопрос 12: {send_dict_survey['step12']}
Вопрос 13: {send_dict_survey['step13']}
Вопрос 14: {send_dict_survey['step14']}
--------------------------------
Написать - @{message.from_user.username}
''')
    # Отправка клиенту
    btn_profile = InlineKeyboardButton(text='Написать мне', url="https://t.me/l_whiter_l")
    inline_kb = InlineKeyboardMarkup(
        inline_keyboard=[[btn_profile]])

    await bot.send_message(message.from_user.id,
        text="Отлично, я получил всю нужную информацию, теперь можешь написать мне в ЛС и я подскажу что можно исправить",
        reply_markup=inline_kb)

    await state.clear()


# ========== База клиентов ==========
def load_database() -> Dict[int, dict]:
    if not os.path.exists(DB_FILE):
        logger.warning(f"{DB_FILE} не найден — база пуста.")
        return {}
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            raw = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        logger.error(f"Ошибка чтения {DB_FILE}: {e}")
        return {}
    if not raw:
        return {}
    result: Dict[int, dict] = {}
    for key, value in raw.items():
        try:
            uid = int(key)
        except (ValueError, TypeError):
            continue
        if not isinstance(value, dict):
            continue
        value.setdefault("pending", [])
        if not isinstance(value["pending"], list):
            value["pending"] = []
        result[uid] = value
    return result


def save_database() -> None:
    serializable = {str(uid): data for uid, data in users_db.items()}
    tmp = DB_FILE + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(serializable, f, ensure_ascii=False, indent=2)
        os.replace(tmp, DB_FILE)
    except OSError as e:
        logger.error(f"Не удалось сохранить {DB_FILE}: {e}")


# ========== Посты ==========
def load_posts() -> List[dict]:
    if not os.path.exists(POSTS_FILE):
        logger.error(f"{POSTS_FILE} не найден.")
        return []
    try:
        with open(POSTS_FILE, "r", encoding="utf-8") as f:
            posts = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        logger.error(f"Ошибка чтения {POSTS_FILE}: {e}")
        return []
    if not isinstance(posts, list) or not posts:
        return []
    valid = []
    for i, post in enumerate(posts):
        if not isinstance(post, dict):
            continue
        if {"photo", "text", "delay"} - post.keys():
            logger.warning(f"Пост #{i}: нет обязательных полей.")
            continue
        try:
            delay = int(post["delay"])
        except (ValueError, TypeError):
            continue
        if delay < 0:
            continue
        valid.append({**post, "delay": delay})
    return valid


def get_post_by_id(post_id: str) -> Optional[dict]:
    for post in load_posts():
        if post.get("id") == post_id:
            return post
    return None


def build_photo(photo: str):
    if photo.startswith("http://") or photo.startswith("https://"):
        return photo
    try:
        return FSInputFile(photo)
    except Exception:
        return photo


# ========== Отправка ==========
async def send_scheduled_post(user_id: int, post: dict) -> bool:
    reply_markup = get_keyboard(post.get("inline"))
    try:
        await bot.send_photo(
            chat_id=user_id,
            photo=build_photo(post["photo"]),
            caption=post.get("text", ""),
            reply_markup=reply_markup,
        )
        logger.info(f"Пост отправлен {user_id}")
        return True
    except Exception as e:
        logger.exception(f"Ошибка отправки {user_id}: {e}")
        return False


async def broadcast_post(post: dict) -> Tuple[int, int]:
    ok, fail = 0, 0
    ids = list(users_db.keys())
    logger.info(f"Рассылка: {len(ids)} получателей.")
    for i, uid in enumerate(ids, start=1):
        if await send_scheduled_post(uid, post):
            ok += 1
        else:
            fail += 1
        await asyncio.sleep(0.05)
        if i % 50 == 0:
            logger.info(f"Рассылка: {i}/{len(ids)} (ok={ok}, fail={fail})")
    logger.success(f"Рассылка завершена: ok={ok}, fail={fail}")
    return ok, fail


def remove_pending(user_id: int, pending_id: str) -> None:
    data = users_db.get(user_id)
    if not data:
        return
    data["pending"] = [p for p in data["pending"] if p["id"] != pending_id]
    save_database()


async def delayed_send(user_id: int, pending_id: str) -> None:
    data = users_db.get(user_id)
    if not data:
        return
    pending = next((p for p in data["pending"] if p["id"] == pending_id), None)
    if not pending:
        return
    send_at = datetime.fromisoformat(pending["send_at"])
    wait = (send_at - datetime.now()).total_seconds()
    if wait > 0:
        await asyncio.sleep(wait)
    pending["sending"] = True
    save_database()

    post = None
    if pending.get("post_id"):
        post = get_post_by_id(pending["post_id"])
    if post is None:
        post = pending.get("snapshot")
    if not post:
        remove_pending(user_id, pending_id)
        return

    if await send_scheduled_post(user_id, post):
        remove_pending(user_id, pending_id)
    else:
        pending["sending"] = False
        save_database()


def schedule_post_for_user(user_id: int, post: dict, delay_minutes: int) -> str:
    pid = uuid.uuid4().hex
    send_at = datetime.now() + timedelta(minutes=delay_minutes)
    users_db[user_id]["pending"].append({
        "id": pid,
        "post_id": post.get("id"),
        "snapshot": {
            "photo": post["photo"],
            "text": post.get("text", ""),
            "inline": post.get("inline"),
        },
        "send_at": send_at.isoformat(),
        "sending": False,
    })
    save_database()
    return pid


def restore_pending_tasks() -> None:
    restored = 0
    now = datetime.now()
    for uid, data in users_db.items():
        fresh = []
        for p in data.get("pending", []):
            if p.get("sending"):
                continue
            fresh.append(p)
        data["pending"] = fresh
        for p in data["pending"]:
            try:
                send_at = datetime.fromisoformat(p["send_at"])
            except (ValueError, KeyError, TypeError):
                continue
            if send_at <= now:
                logger.info(f"{uid}: отправка {p.get('id')} просрочена — шлём сразу.")
            asyncio.create_task(delayed_send(uid, p["id"]))
            restored += 1
    save_database()
    logger.info(f"Восстановлено задач: {restored}")


# ========== /start ==========
@router.message(Command("start"))
async def cmd_start(message: Message):
    user = message.from_user
    uid = user.id
    if uid in users_db:
        btn_start_1 = InlineKeyboardButton(text='Пройти опрос', callback_data="get_survey")
        btn_start_2 = InlineKeyboardButton(text='30 ошибок при похудении', callback_data="inl_start_2")
        inline_kb = InlineKeyboardMarkup(
            inline_keyboard=[[btn_start_1], [btn_start_2]])

        await message.answer(
            text="Забирай бесплатный материал прямо сейчас 👇\n\n1) Опрос: почему не получается похудеть/набрать вес?\nДавай я помогу тебе выяснить, в чём проблема.\n\n2) 30 причин, почему не получается похудеть\nПохудеть на самом деле просто, если знать, на что смотреть.\n\n3) ...",
            reply_markup=inline_kb)

        return

    users_db[uid] = {
        "username": user.username or "без_username",
        "user_id": uid,
        "reg_date": datetime.now().isoformat(),
        "pending": [],
    }

    save_database()
    logger.success(f"Новый пользователь: {uid}")

    posts = load_posts()
    if not posts:
        await message.answer(
            "<b>Привет!</b> 👋\nМы рады тебя видеть тут!\n\nЭто бот-помощник для людей, которые хотят что-то поменять в своей жизни и сделать её намного лучше.\n\nЗдесь ты будешь получать полезные материалы, которые сделают твой путь проще.⬇️"
        )
        return

    await message.answer(
        f"<b>Привет {user.full_name}!</b> 👋\nМы рады тебя видеть тут!\n\nЭто бот-помощник для людей, которые хотят что-то поменять в своей жизни и сделать её намного лучше.\n\nЗдесь ты будешь получать полезные материалы, которые сделают твой путь проще.⬇️"
    )

    await asyncio.sleep(3)

    btn_start_1 = InlineKeyboardButton(text='Пройти опрос', callback_data="get_survey")
    btn_start_2 = InlineKeyboardButton(text='30 ошибок при похудении', callback_data="inl_start_2")
    inline_kb = InlineKeyboardMarkup(
        inline_keyboard=[[btn_start_1],[btn_start_2]])

    await message.answer(
        text="Забирай бесплатный материал прямо сейчас 👇\n\n1) Опрос: почему не получается похудеть/набрать вес?\nДавай я помогу тебе выяснить, в чём проблема.\n\n2) 30 причин, почему не получается похудеть\nПохудеть на самом деле просто, если знать, на что смотреть.\n\n3) ...",
        reply_markup=inline_kb)

    for post in posts:
        pid = schedule_post_for_user(uid, post, post["delay"])
        asyncio.create_task(delayed_send(uid, pid))


# ========== /notification (только админы) ==========
@router.message(Command("notification"))
async def cmd_notification(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("⛔ Команда только для админов.")
        return
    # На случай, если предыдущая рассылка не была завершена — чистим её файл
    old = await state.get_data()
    old_path = old.get("photo_path")
    if old_path and os.path.exists(old_path):
        try:
            os.remove(old_path)
        except OSError:
            pass
    await state.clear()
    await state.set_state(NotificationStates.waiting_photo)
    await message.answer("📸 Шаг 1/3: отправьте фото (именно как Фото, не файлом).")
    logger.info(f"Админ {message.from_user.id} начал /notification")


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext):
    if await state.get_state() is None:
        await message.answer("Нечего отменять.")
        return
    # Убираем скачанный файл, если он был
    data = await state.get_data()
    path = data.get("photo_path")
    if path and os.path.exists(path):
        try:
            os.remove(path)
            logger.debug(f"Удалён отменённый файл {path}")
        except OSError as e:
            logger.warning(f"Не удалось удалить {path}: {e}")
    await state.clear()
    await message.answer("❌ Отменено.")


# --- Шаг 1: фото (скачиваем во временный файл) ---
@router.message(NotificationStates.waiting_photo, F.photo)
async def notification_photo(message: Message, state: FSMContext):
    photo = message.photo[-1]   # максимальный размер

    if photo.file_size and photo.file_size > MAX_DOWNLOAD_BYTES:
        await message.answer(
            f"❌ Фото слишком большое ({photo.file_size // 1024 // 1024} МБ). "
            f"Максимум — 20 МБ. Пришлите меньше."
        )
        return

    os.makedirs(TMP_DIR, exist_ok=True)
    path = os.path.join(TMP_DIR, f"broadcast_{uuid.uuid4().hex}.jpg")

    try:
        await bot.download(photo, destination=path)
    except Exception as e:
        logger.exception(f"Не удалось скачать фото: {e}")
        # подчистим, если файл частично создался
        if os.path.exists(path):
            try:
                os.remove(path)
            except OSError:
                pass
        await message.answer("❌ Не удалось скачать фото. Попробуйте ещё раз.")
        return

    await state.update_data(photo_path=path)
    await state.set_state(NotificationStates.waiting_text)
    await message.answer("📝 Шаг 2/3: отправьте текст поста.")
    logger.debug(f"Админ {message.from_user.id}: фото сохранено в {path}")


@router.message(NotificationStates.waiting_photo)
async def notification_photo_invalid(message: Message):
    await message.answer("Нужно фото, отправленное как Фото. Попробуйте ещё раз.")


# --- Шаг 2: текст ---
@router.message(NotificationStates.waiting_text, F.text)
async def notification_text(message: Message, state: FSMContext):
    await state.update_data(text=message.html_text)
    await state.set_state(NotificationStates.waiting_inline)
    await message.answer(
        "🔗 Шаг 3/3: имя инлайн-кнопки (например, `come_fucksecret`) или /skip.\n\n"
        f"Доступные: {', '.join(BUTTONS.keys())}"
    )


@router.message(NotificationStates.waiting_text)
async def notification_text_invalid(message: Message):
    await message.answer("Нужен текст.")


# --- Шаг 3: inline ---
@router.message(NotificationStates.waiting_inline, Command("skip"))
async def notification_inline_skip(message: Message, state: FSMContext):
    await _finish_notification(message, state, inline=None)


@router.message(NotificationStates.waiting_inline, F.text)
async def notification_inline(message: Message, state: FSMContext):
    inline = message.text.strip()
    if inline not in BUTTONS:
        await message.answer(
            f"❌ Кнопка {inline!r} не найдена.\n"
            f"Доступные: {', '.join(BUTTONS.keys())}\n"
            f"Или /skip."
        )
        return
    await _finish_notification(message, state, inline=inline)


async def _finish_notification(message: Message, state: FSMContext, inline: Optional[str]):
    data = await state.get_data()
    await state.clear()

    photo_path = data.get("photo_path")
    if not photo_path or not os.path.exists(photo_path):
        await message.answer("❌ Фото потерялось. Начните /notification заново.")
        return

    post = {
        "photo": photo_path,     # → FSInputFile в send_scheduled_post
        "text": data.get("text", ""),
        "inline": inline,
    }

    await message.answer(f"🚀 Рассылка для {len(users_db)} пользователей...")
    logger.info(f"Админ {message.from_user.id} запустил рассылку (inline={inline!r})")

    ok, fail = 0, 0
    try:
        ok, fail = await broadcast_post(post)
    finally:
        # Удаляем использованный файл в любом случае
        if os.path.exists(photo_path):
            try:
                os.remove(photo_path)
                logger.debug(f"Удалён использованный файл {photo_path}")
            except OSError as e:
                logger.warning(f"Не удалось удалить {photo_path}: {e}")

    await message.answer(f"✅ Готово.\nУспешно: {ok}\nОшибок: {fail}")


# ========== Запуск ==========
async def main():
    logger.add(
        "logs/bot_{time:YYYY-MM-DD}.log",
        rotation="00:00",
        retention="14 days",
        level="DEBUG",
        encoding="utf-8",
        enqueue=True,
    )

    import logging as std_logging

    class InterceptHandler(std_logging.Handler):
        def emit(self, record):
            try:
                level = logger.level(record.levelname).name
            except ValueError:
                level = record.levelno
            logger.opt(depth=6, exception=record.exc_info).log(level, record.getMessage())

    std_logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)
    for name in ("aiogram", "asyncio"):
        std_logging.getLogger(name).setLevel(std_logging.DEBUG)
        std_logging.getLogger(name).handlers = [InterceptHandler()]

    global users_db
    users_db = load_database()
    logger.info(f"Клиентов в базе: {len(users_db)}")

    restore_pending_tasks()

    logger.info("Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())