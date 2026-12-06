"""
╔══════════════════════════════════════════════════════════════════╗
║           AUTO POST REFRESHER — USER SESSION MODE (CHAIN CHANNELS)              ║
╚══════════════════════════════════════════════════════════════════╝

  ✅ নির্ধারিত সময়ে Account connect হয়, কাজ শেষে disconnect।
     সারাদিন Account active থাকে না

  📌 CHANNEL_USERNAME কীভাবে পাবেন?
     Telegram-এ চ্যানেলে যান → Info → Username (t.me/xxxxx)
     শুধু "xxxxx" অংশটুকু দিন (@ ছাড়া)।
     Username না থাকলে CHANNEL_ID দিয়ে রাখুন, বট নিজে খুঁজে নেবে।
"""

# ====================================================================
#                   ⚙️  CONFIGURATION  ⚙️
#         (শুধু এই অংশ পরিবর্তন করুন — বাকি কোডে হাত দেবেন না)
# ====================================================================

# 🔑 Telegram Credentials (https://my.telegram.org) #pygram session এটা
API_ID         = 37001641
API_HASH       = "75aaefa6b305facc4745d25eb1fcf9f4"
SESSION_STRING = "BQIIe4IAOVY8Maf6tHPWhP5SS2a0vm5hIeOb1P1139MhAFr7lD95448UTPZ8RbvY6Gs9dVIE4y_JkhNMU2EsZR2bZISvsw5c8UliSsP7TOAicoxlzCrmQ3jpLctLuhz106T8nPnogsLeTq6FZMCLxU6GI8aNHAk6DBFbAACwgKL886UDHwWziu930msy_QkSlIKBO6fz9TrRZqzX6vSjLPnhUTCSLOkTEWN-5V_w7FRznXeJrjXJdlDUDmJxCIhjg2uKNf4G4dNozWGc-s3TZrauRShzYwV616dQMDXZuEOFjuYfT2OkvSM8uorwJPcxs7JiDf5jUhbK6AeDA9cXRihSWxsD3AAAAAISgrD2AA"

# 📢 SOURCE CONFIG — Source channel-এর সব সেটিং একসাথে রাখুন
# Username @ ছাড়া লিখুন। Username না থাকলে শুধু id রেখে username="" দিন।
# Source-এর schedule এখানেই থাকবে।
SOURCE_CONFIG = {
    "name": "Al qalam 365",
    "username": "ALQalam365",
    "id": -1003797236998,
    "ai_image_caption_enabled": False,
    "search_tags": "#ALQalamBD",
    "caption_tags": "",
    "friday_caption_tags": "#Jumuah_Mubarak",
    "schedule_times": [
        ("12:00", "AM"),
        ("03:45", "AM"),
        ("03:45", "PM"),
        ("10:30", "AM"),
        ("10:30", "PM"),
    ],
    "friday_schedule_times": [
        ("12:00", "AM"),
        ("08:30", "AM"),
        ("01:15", "PM"),
    ],
}

# পুরনো variable name-গুলো code-এর compatibility-এর জন্য রাখা হয়েছে।
CHANNEL_USERNAME = SOURCE_CONFIG["username"]
CHANNEL_ID = SOURCE_CONFIG["id"]
SOURCE_SEARCH_TAGS = SOURCE_CONFIG["search_tags"]
SOURCE_CAPTION_TAGS = SOURCE_CONFIG["caption_tags"]
FRIDAY_SOURCE_CAPTION_TAGS = SOURCE_CONFIG["friday_caption_tags"]
SCHEDULE_TIMES = SOURCE_CONFIG["schedule_times"]
FRIDAY_SCHEDULE_TIMES = SOURCE_CONFIG["friday_schedule_times"]

# AI image-caption settings.
# এখানে নিজের Gemini key ১ ও ২ বসাতে পারেন। নিরাপত্তার জন্য environment variable
# GEMINI_API_KEY_1 / GEMINI_API_KEY_2 ব্যবহার করাই ভালো; খালি slot নিজে থেকে বাদ যাবে।
GEMINI_API_KEYS = [
    "🫯A🥱Q.A🌼b8RN🫰6LqhAQ🍂9uhM-B3🦋brI5HwEzq🌹CoQ23kTuhx9🍁LS-E-bqceAJw💔",  # Gemini API key 1
    "👌A🌺Q.A🦋b8RN🤣6I55Og🌺fpVNGo6🏵️1vBkZLLdr😬W7TEgFC💔aH08cJ8🌿mVQcD0sgQ🤣", # Gemini API key 2
    "🥺A👑Q.A😭b8RN💔6LnBs48🌺aia9UUS🏵️Bxwn3J5Wmk🍂tfpHh28🙌hoFXn5a7🌿Fy-amw🤲",
    "🦋A💡Q.A🫰b8RN6K🥶DBen4L8T🥱OWzN9WLqN🌿LcPB0oLnc🍁HK69XBel4R😜tU6Pt_w💜",
  # আরও key দরকার হলে এখানে নতুন line যোগ করুন:
    # "আপনার Gemini API key 3",
]
AI_IMAGE_CAPTION_ENABLED = True  # channel config-এ False হলে ওই channel-এ বন্ধ থাকবে
GEMINI_MODEL = "gemini-3.5-flash-lite"
AI_IMAGE_CAPTION_ONLY_IF_EMPTY = True
AI_IMAGE_CAPTION_PROMPT = (
    "এই ইসলামিক পোস্টের image দেখে channel-এর জন্য caption তৈরি করুন। Source-এ কোনো text caption নেই, "
    "তাই ছবির লেখা বুঝে নিচের নিয়মে final caption লিখুন। ছবির মূল Bengali quote/আয়াত, প্রয়োজনীয় "
    "সূরা-নাম ও আয়াত নম্বর, হাদিসের বক্তব্য ও reference, অথবা দোয়ার লেখা রাখুন। "
    "ছবিতে Quran-এর আয়াত বা স্পষ্ট দোয়া থাকলে তার Arabic text-ও হুবহু রাখুন; শুধু decorative Arabic, "
    "logo, title বা অর্থহীন অলংকারমূলক লেখা caption-এ লিখবেন না। ছবির বক্তব্যের সঙ্গে সম্পর্কহীন "
    "design credit সাধারণত বাদ দিন। কোনো summary, দৃশ্যের বর্ণনা, অনুমান বা নিজের কথা যোগ করবেন না। "
    "যে লেখা নেবেন তা যতটা সম্ভব হুবহু ও একই line break-এ লিখুন। ছবিতে কোনো লেখা bold/গাঢ় হলে "
    "শুধু সেই অংশের চারপাশে <b> ও </b> দিন। ছবির বাইরের Telegram UI, channel header, সময়, view count "
    "বা hashtag লিখবেন না। শুধু final caption text দিন—কোনো heading বা ব্যাখ্যা নয়।"
)

# 📢 TARGET CONFIG — প্রতিটি target-এর সব সেটিং ও নিজস্ব schedule এক block-এ
# নতুন target যোগ করতে নিচের যেকোনো block copy করে name/username/id/schedule বদলান।
# Fan-out: Source → Target 1 এবং Source → Dawah364
# Source, Target 1 এবং Dawah364-এর schedule আলাদা হতে পারে; প্রতিটি target
# নিজের সময়ে Source থেকে নিজের oldest eligible post নেয়।
TARGET_CHANNELS = [
    {
        "name": "Target 1",
        "username": "Islamic_Stor",
        "id": -1003704917412,
        "ai_image_caption_enabled": False,
        "auto_username_tags": True,
        "legacy_search_tags": "#IslamicStore",
        "schedule_times": [
            ("01:15", "PM"),
            ("04:30", "PM"),
            ("11:30", "AM"),
            ("05:00", "AM"),
        ],
        "approval_enabled": True,
        "join_requests_per_run": 100,
    },
    {
        "name": "Dawah364",
        "username": "Dawah364",
        "id": -1004329034994,
        "ai_image_caption_enabled": True,
        "auto_username_tags": True,
        "legacy_search_tags": "#Dawah364",
        "schedule_times": [
            ("06:30", "AM"),
            ("09:15", "AM"),
            ("02:30", "PM"),
            ("06:15", "PM"),
        ],
        "approval_enabled": True,
        "join_requests_per_run": 100,
    },
]

# JOIN_REQUESTS_PER_RUN হলো channel-specific limit না দিলে ব্যবহৃত legacy default;
# approval_enabled=True/False দিয়ে প্রতিটি target-এর approval চালু/বন্ধ করুন।
JOIN_REQUESTS_PER_RUN = 80

# Source এবং Target schedule উপরের নিজ নিজ config block-এ আছে।
# Format: ("ঘণ্টা:মিনিট", "AM/PM") — যত খুশি সময় যোগ করা যাবে।

# 📦 Refresh policy
# প্রতিটি scheduled time-এ source channel-এর সব পোস্টের মধ্যে
# সবচেয়ে পুরনো matching/tagged পোস্টটি একটিমাত্র refresh হবে।
# কোনো history limit বা মোট পোস্টের সংখ্যা এখানে সেট করার দরকার নেই।


# ====================================================================
#           🔧 নিচের কোড পরিবর্তন করার প্রয়োজন নেই
# ====================================================================

import asyncio
import base64
import logging
import json
import os
import re
import urllib.request
import urllib.error
import pytz
from datetime import datetime
from threading import Thread, Lock

# Python 3.12+ fix: event loop must exist before Pyrogram loads
try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

import time
from flask import Flask
from pyrogram import Client, enums
from pyrogram.types import MessageEntity
from pyrogram.errors import FloodWait, MessageDeleteForbidden, MessageIdInvalid

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

DHAKA_TZ    = pytz.timezone("Asia/Dhaka")
JUMUAH_TAGS = {"#jumuah", "#jumah"}
# এই file-টি deploy/restart-এর পরও রেখে দিন; এতে আগের channel usernames থাকে।
_USERNAME_HISTORY_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "channel_username_history.json"
)


# ── AM/PM → 24-hour ────────────────────────────────────────────────
def parse_ampm(time_str: str, ampm: str):
    try:
        h, m = map(int, time_str.strip().split(":"))
        p = ampm.strip().upper()
    except (AttributeError, TypeError, ValueError):
        raise ValueError(f"Invalid time: {time_str!r}; use H:MM")
    if not 1 <= h <= 12 or not 0 <= m <= 59 or p not in {"AM", "PM"}:
        raise ValueError(f"Invalid time: {time_str!r} {ampm!r}; use H:MM AM/PM")
    if p == "AM":
        if h == 12: h = 0
    elif p == "PM":
        if h != 12: h += 12
    return h, m


def schedule_for(now=None):
    """
    নির্দিষ্ট দিনের জন্য কার্যকর সময়সূচি ফেরত দেয়।

    Friday list খালি থাকলে পুরনো SCHEDULE_TIMES fallback হিসেবে থাকে,
    যাতে নতুন কনফিগ না দিলেও আগের আচরণ নষ্ট না হয়।
    """
    current = now or datetime.now(DHAKA_TZ)
    if current.weekday() == 4 and FRIDAY_SCHEDULE_TIMES:
        return FRIDAY_SCHEDULE_TIMES
    return SCHEDULE_TIMES


def format_schedule(schedule_times) -> list:
    """সময়গুলোকে মানুষের পড়ার উপযোগী ১২ ঘণ্টার format-এ দেখায়।"""
    labels = []
    for ts, period in schedule_times:
        h, m = parse_ampm(ts, period)
        h12 = h % 12 or 12
        ap = "AM" if h < 12 else "PM"
        labels.append(f"{h12}:{m:02d} {ap}")
    return labels


def parse_tags(tag_text: str) -> list:
    """কমা বা space-separated tag config-কে unique tag list-এ পরিণত করে।"""
    tags = []
    seen = set()
    for raw in re.split(r"[,\s]+", tag_text or ""):
        tag = raw.strip()
        if not tag:
            continue
        if not tag.startswith("#"):
            tag = f"#{tag}"
        key = tag.casefold()
        if key not in seen:
            tags.append(tag)
            seen.add(key)
    return tags


def caption_without_tags(caption: str) -> str:
    """Caption-এর পুরনো hashtag এবং paired @mention সরিয়ে মূল লেখা রাখে।"""
    # আগে তৈরি করা "#Tag , @Tag" জোড়া একসাথে সরাই, unrelated @mention নয়।
    base = re.sub(
        r"(?<!\w)#[^\s#]+\s*,\s*@[A-Za-z0-9_]+", "", caption or ""
    )
    base = re.sub(r"(?<!\w)#[^\s#]+", "", base)
    base = re.sub(r"[ \t]+\n", "\n", base)
    return re.sub(r"\n{3,}", "\n\n", base).strip()


def _strip_bold_markers(caption: str):
    """AI-এর <b>...</b> marker সরিয়ে Telegram Bold entities তৈরি করে।"""
    pattern = re.compile(r"<b>(.*?)</b>", flags=re.IGNORECASE | re.DOTALL)
    pieces = []
    entities = []
    cursor = 0
    for match in pattern.finditer(caption or ""):
        plain_before = caption[cursor:match.start()]
        pieces.append(plain_before)
        bold_text = match.group(1)
        bold_offset = _utf16_length("".join(pieces))
        pieces.append(bold_text)
        entities.append(MessageEntity(
            type=enums.MessageEntityType.BOLD,
            offset=bold_offset,
            length=_utf16_length(bold_text),
        ))
        cursor = match.end()
    pieces.append(caption[cursor:])
    return "".join(pieces), entities


def caption_with_tags(caption: str, tag_config: str) -> str:
    """Caption-এর শেষে প্রতিটি tag-কে #Tag , @Tag pair হিসেবে যোগ করে।"""
    base = caption_without_tags(caption)
    paired_tags = " ".join(
        f"{tag} , @{tag[1:]}" for tag in parse_tags(tag_config)
    )
    if base and paired_tags:
        return f"{base}\n\n{paired_tags}"
    return base or paired_tags


# ── Fired-slot tracker (restart-proof) ────────────────────────────
# "YYYY-MM-DD HH:MM" ফরম্যাটে চলে-যাওয়া slot ফাইলে রাখে।
# Restart হলেও ফাইল টিকে থাকে → একই মিনিটে দুবার চলবে না।
_SLOTS_FILE = "fired_slots.txt"
# A short grace window prevents a scheduled run being lost when the
# scheduler wakes a few seconds late after a restart/deploy.
SLOT_GRACE_SECONDS = 90
_REFRESH_LOCK = Lock()

def _load_slots() -> set:
    try:
        with open(_SLOTS_FILE) as f:
            return {ln.strip() for ln in f if ln.strip()}
    except FileNotFoundError:
        return set()

def _persist_slot(slot: str):
    """slot key ফাইলে লিখে রাখে (append)।"""
    try:
        with open(_SLOTS_FILE, "a") as f:
            f.write(slot + "\n")
    except Exception as e:
        logger.warning(f"⚠️  slot সেভ হয়নি: {e}")

def _prune_slots(slots: set) -> set:
    """আজকের আগের পুরনো slot ছেঁটে ফেলে — ফাইল ছোট রাখে।"""
    today = datetime.now(DHAKA_TZ).strftime("%Y-%m-%d")
    kept  = {s for s in slots if s.startswith(today)}
    try:
        with open(_SLOTS_FILE, "w") as f:
            f.write("\n".join(kept) + ("\n" if kept else ""))
    except Exception:
        pass
    return kept

def _edge_schedule(target_index: int, now=None):
    """Target schedule None হলে legacy root schedule/fallback বজায় রাখে."""
    current = now or datetime.now(DHAKA_TZ)
    config = TARGET_CHANNELS[target_index]
    if current.weekday() == 4:
        friday = config.get("friday_schedule_times")
        if friday is None:
            friday = FRIDAY_SCHEDULE_TIMES
        if friday:
            return friday
    regular = config.get("schedule_times")
    return SCHEDULE_TIMES if regular is None else regular


def _edge_slot_key(target_index: int, slot_time: str) -> str:
    return f"{target_index}|{slot_time}"


def _prefill_past_slots(fired: set) -> set:
    """Source fan-out ও প্রতিটি target self-refresh-এর পুরনো slot skip করে।"""
    now = datetime.now(DHAKA_TZ)
    today = now.strftime("%Y-%m-%d")
    schedules = [("source", SCHEDULE_TIMES)]
    schedules.extend(
        (f"target|{index}", _edge_schedule(index, now))
        for index in range(len(TARGET_CHANNELS))
    )
    for prefix, schedule in schedules:
        for ts, period in schedule:
            h, m = parse_ampm(ts, period)
            scheduled_at = now.replace(hour=h, minute=m, second=0, microsecond=0)
            if (now - scheduled_at).total_seconds() > SLOT_GRACE_SECONDS:
                key = f"{prefix}|{today} {h:02d}:{m:02d}"
                if key not in fired:
                    fired.add(key)
                    _persist_slot(key)
    return fired


def _scheduled_slot_for(now, schedule_times):
    """এই মুহূর্তে চালানোর মতো scheduled slot থাকলে তার key ফেরত দেয়।"""
    for ts, period in schedule_times:
        h, m = parse_ampm(ts, period)
        scheduled_at = now.replace(
            hour=h, minute=m, second=0, microsecond=0
        )
        age_seconds = (now - scheduled_at).total_seconds()
        if 0 <= age_seconds <= SLOT_GRACE_SECONDS:
            return scheduled_at.strftime("%Y-%m-%d %H:%M")
    return None


# ── Channel peer resolve (username → ID cache) ─────────────────────
async def resolve_channel(client: Client) -> int:
    """Channel ID-কে স্থায়ী identity ধরে username resolve/fallback করে।"""
    if CHANNEL_USERNAME:
        try:
            chat = await client.get_chat(CHANNEL_USERNAME)
            if CHANNEL_ID is None or int(chat.id) == int(CHANNEL_ID):
                logger.info(f"📢 Source: {chat.title} (id={chat.id})")
                return chat.id
            logger.warning(
                f"⚠️ Configured Source username এখন অন্য chat-এ resolve হয়েছে "
                f"(id={chat.id}); নিরাপত্তার জন্য ID={CHANNEL_ID} fallback হবে"
            )
        except Exception as e:
            logger.warning(f"⚠️ Source username resolve হয়নি: {e} — ID fallback চেষ্টা করছি...")

    async for dialog in client.get_dialogs():
        if CHANNEL_ID is not None and int(dialog.chat.id) == int(CHANNEL_ID):
            logger.info(f"📢 Source ID থেকে পাওয়া: {dialog.chat.title}")
            return dialog.chat.id
    raise RuntimeError(f"Source channel পাওয়া যায়নি (ID={CHANNEL_ID}, Username={CHANNEL_USERNAME})")


async def resolve_configured_channel(client: Client, channel_config: dict):
    """Configured ID verify করে; username বদলালে dialog ID দিয়ে channel খুঁজে।"""
    username = (channel_config.get("username") or "").strip().lstrip("@")
    channel_id = channel_config.get("id")
    if username:
        try:
            chat = await client.get_chat(username)
            if channel_id is None or int(chat.id) == int(channel_id):
                logger.info(f"📢 {channel_config.get('name', 'Channel')}: {chat.title} (id={chat.id})")
                return chat
            logger.warning(
                f"⚠️ {channel_config.get('name', 'Channel')} username অন্য chat-এ গেছে "
                f"(id={chat.id}); ID={channel_id} দিয়ে resolve হবে"
            )
        except Exception as e:
            logger.warning(f"⚠️ {channel_config.get('name', 'Channel')} username resolve হয়নি: {e}")
    async for dialog in client.get_dialogs():
        if channel_id is not None and int(dialog.chat.id) == int(channel_id):
            logger.info(f"📢 {channel_config.get('name', 'Channel')} ID থেকে পাওয়া: {dialog.chat.title}")
            return dialog.chat
    raise RuntimeError(
        f"Channel পাওয়া যায়নি ({channel_config.get('name')}, ID={channel_id}, Username={username})"
    )


def remember_channel_usernames(chat, configured_username: str = None) -> list:
    """Stable chat ID অনুযায়ী configured, previous ও current usernames সংরক্ষণ করে."""
    chat_key = str(int(chat.id))
    history = {}
    try:
        with open(_USERNAME_HISTORY_FILE, encoding="utf-8") as f:
            loaded = json.load(f)
            if isinstance(loaded, dict):
                history = loaded
    except FileNotFoundError:
        pass
    except Exception as e:
        logger.warning(f"⚠️ Username history পড়া যায়নি: {e}")

    names = list(history.get(chat_key, []))
    for value in (configured_username, getattr(chat, "username", None)):
        name = (value or "").strip().lstrip("@")
        if name and re.fullmatch(r"[A-Za-z0-9_]+", name) and name not in names:
            names.append(name)
    names = names[-20:]
    history[chat_key] = names
    try:
        temp_path = _USERNAME_HISTORY_FILE + ".tmp"
        with open(temp_path, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
        os.replace(temp_path, _USERNAME_HISTORY_FILE)
    except Exception as e:
        logger.warning(f"⚠️ Username history সেভ হয়নি: {e}")
    return names


async def approve_target_join_requests(client: Client, target_channel_id: int, limit: int) -> int:
    """Pending join request থেকে configured limit পর্যন্ত approve করে।"""
    approved = 0
    try:
        async for request in client.get_chat_join_requests(
            target_channel_id,
            limit=limit,
        ):
            user = getattr(request, "from_user", None) or getattr(request, "user", None)
            user_id = getattr(user, "id", None)
            if user_id is None:
                logger.warning("⚠️ Join request-এ user ID পাওয়া যায়নি — skip")
                continue

            try:
                await client.approve_chat_join_request(target_channel_id, user_id)
                approved += 1
                logger.info(
                    f"✅ Target join request approved: "
                    f"{getattr(user, 'first_name', '')} (id={user_id})"
                )
            except FloodWait as e:
                logger.warning(
                    f"⏳ Approval FloodWait {e.value}s — এই run-এ {approved}টি approve হয়েছে"
                )
                await asyncio.sleep(e.value + 1)
                break
            except Exception as request_err:
                logger.warning(
                    f"⚠️ Join request approve ব্যর্থ (id={user_id}): {request_err}"
                )
    except FloodWait as e:
        logger.warning(f"⏳ Join request list-এ FloodWait {e.value}s")
        await asyncio.sleep(e.value)
    except Exception as e:
        logger.warning(f"⚠️ Target join request পড়া যায়নি: {e}")

    logger.info(
        f"👥 Target channel join approval: {approved}/{limit}"
    )
    return approved


def channel_tag_config(
    channel_config: dict, is_friday: bool, actual_username: str = None
) -> str:
    """Resolved Telegram username-কে এই channel-এর hashtag হিসেবে ফেরত দেয়."""
    username = (actual_username or "").strip().lstrip("@")
    if channel_config.get("auto_username_tags", True) and re.fullmatch(r"[A-Za-z0-9_]+", username):
        return f"#{username}"
    if channel_config.get("is_source"):
        return FRIDAY_SOURCE_CAPTION_TAGS if is_friday else SOURCE_CAPTION_TAGS
    return (
        channel_config.get("friday_caption_tags", "")
        if is_friday else channel_config.get("caption_tags", "")
    )


def _utf16_length(value: str) -> int:
    return len(value.encode("utf-16-le")) // 2


def channel_caption_payload(
    caption: str,
    channel_config: dict,
    is_friday: bool,
    actual_username: str = None,
):
    """Caption text এবং শুধু channel handle pair-এর bold entity তৈরি করে."""
    username = (actual_username or "").strip().lstrip("@")
    auto_handle = bool(
        channel_config.get("auto_username_tags", True)
        and re.fullmatch(r"[A-Za-z0-9_]+", username)
    )
    tag_config = channel_tag_config(channel_config, is_friday, username)
    pairs = [f"{tag} , @{tag[1:]}" for tag in parse_tags(tag_config)]
    pair_text = " ".join(pairs)
    marker_tags = []
    if is_friday and auto_handle:
        marker_config = channel_config.get(
            "friday_marker_tags", FRIDAY_SOURCE_CAPTION_TAGS
        )
        marker_tags = parse_tags(marker_config)

    base = caption_without_tags(caption)
    base, caption_entities = _strip_bold_markers(base)
    body_parts = marker_tags + ([pair_text] if pair_text else [])
    body = " ".join(body_parts)
    prefix = base + ("\n\n" if base and body else "")
    rendered = prefix + body

    entities = list(caption_entities)
    if pair_text:
        bold_prefix = prefix
        if marker_tags:
            bold_prefix += " ".join(marker_tags) + " "
        entities.append(MessageEntity(
            type=enums.MessageEntityType.BOLD,
            offset=_utf16_length(bold_prefix),
            length=_utf16_length(pair_text),
        ))
    return rendered, entities


def channel_caption(caption: str, channel_config: dict, is_friday: bool) -> str:
    """Compatibility helper; scheduled posts use channel_caption_payload."""
    text, _ = channel_caption_payload(caption, channel_config, is_friday)
    return text


def bold_tag_entities(caption: str, tag_config: str) -> list:
    """Legacy helper; offset is correct whether or not the caption has body text."""
    base = caption_without_tags(caption)
    pairs = " ".join(f"{tag} , @{tag[1:]}" for tag in parse_tags(tag_config))
    if not pairs:
        return []
    prefix = base + ("\n\n" if base else "")
    return [MessageEntity(
        type=enums.MessageEntityType.BOLD,
        offset=_utf16_length(prefix),
        length=_utf16_length(pairs),
    )]


def configured_search_tags(
    channel_config: dict, is_friday: bool, actual_username: str = None,
    known_usernames=None,
) -> list:
    """Channel-এর বর্তমান username tag ও প্রয়োজনীয় legacy marker মিলিয়ে দেয়."""
    values = []
    username = (actual_username or "").strip().lstrip("@")
    if re.fullmatch(r"[A-Za-z0-9_]+", username):
        values.append(f"#{username}")
    for old_name in known_usernames or []:
        if re.fullmatch(r"[A-Za-z0-9_]+", old_name):
            values.append(f"#{old_name}")
    if channel_config.get("is_source"):
        values.extend([SOURCE_SEARCH_TAGS, FRIDAY_SOURCE_CAPTION_TAGS if is_friday else ""])
    else:
        values.extend([
            channel_config.get("search_tags", ""),
            channel_config.get("legacy_search_tags", ""),
        ])
        if is_friday:
            values.append(channel_config.get("friday_marker_tags", FRIDAY_SOURCE_CAPTION_TAGS))
    tags = []
    seen = set()
    for value in values:
        for tag in parse_tags(value):
            key = tag.casefold()
            if key not in seen:
                tags.append(tag)
                seen.add(key)
    return tags


def channel_post_is_eligible(
    caption: str, channel_config: dict, is_friday: bool,
    actual_username: str = None, known_usernames=None,
) -> bool:
    text_value = (caption or "").casefold()
    tags = configured_search_tags(
        channel_config, is_friday, actual_username, known_usernames
    )
    has_channel_tag = any(tag.casefold() in text_value for tag in tags)
    if is_friday:
        return has_channel_tag and any(tag in text_value for tag in JUMUAH_TAGS)
    return has_channel_tag and not any(tag in text_value for tag in JUMUAH_TAGS)


def _caption_has_meaningful_text(caption: str) -> bool:
    """Return False for empty captions or captions containing only hashtags/mentions."""
    cleaned = re.sub(r"[#@][A-Za-z0-9_]+", "", caption or "")
    return bool(cleaned.strip(" \t\r\n,.-"))


def _gemini_api_keys() -> list:
    """Config/environment keys থেকে emoji ও অবৈধ character বাদ দিয়ে unique list ফেরত দেয়।"""
    def clean_key(value) -> str:
        # Gemini key-তে রাখা emoji, space বা অন্য Unicode separator সরানো হয়।
        # Valid key characters: ASCII letters, digits, dot, underscore, hyphen.
        return re.sub(r"[^A-Za-z0-9._-]", "", str(value or "").strip())

    candidates = list(GEMINI_API_KEYS or [])
    candidates.extend([
        os.getenv("GEMINI_API_KEY_1", ""),
        os.getenv("GEMINI_API_KEY_2", ""),
        os.getenv("GEMINI_API_KEY", ""),
    ])
    keys, seen = [], set()
    for value in candidates:
        key = clean_key(value)
        if key and key not in seen:
            keys.append(key)
            seen.add(key)
    return keys


def _extract_gemini_response_text(payload: dict) -> str:
    """Gemini generateContent response থেকে text বের করে।"""
    chunks = []
    for candidate in payload.get("candidates", []) or []:
        content = candidate.get("content") or {}
        for part in content.get("parts", []) or []:
            text = part.get("text")
            if isinstance(text, str) and text.strip():
                chunks.append(text.strip())
    return "\n".join(chunks).strip()


def _gemini_call_sync(
    image_bytes: bytes, mime_type: str, prompt: str, model: str, api_key: str
) -> str:
    """একটি নির্দিষ্ট Gemini key/model দিয়ে image prompt চালায়।"""
    image_data = base64.b64encode(image_bytes).decode("ascii")
    body = {
        "contents": [{
            "parts": [
                {"inline_data": {"mime_type": mime_type, "data": image_data}},
                {"text": prompt},
            ]
        }],
        "generationConfig": {"temperature": 0.1, "maxOutputTokens": 600},
    }
    endpoint = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{model}:generateContent?key={api_key}"
    )
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        payload = json.loads(response.read().decode("utf-8"))
    result = _extract_gemini_response_text(payload)
    if not result:
        raise RuntimeError("Gemini returned an empty response")
    return result[:1800].strip()


def _gemini_caption_pipeline_sync(image_bytes: bytes, mime_type: str) -> str:
    """প্রথমে draft, পরে আলাদা key দিয়ে verification/correction চালায়।"""
    keys = _gemini_api_keys()
    if not keys:
        raise RuntimeError(
            "Gemini API key configured নয়; GEMINI_API_KEYS বা GEMINI_API_KEY_1/2 দিন"
        )

    draft_key_index = None
    draft = None
    last_error = None
    failed_draft_indices = set()
    # Key 1 আগে; limit/error হলে পরের key draft হিসেবে কাজ করবে।
    for index, api_key in enumerate(keys):
        try:
            draft = _gemini_call_sync(
                image_bytes, mime_type, AI_IMAGE_CAPTION_PROMPT,
                GEMINI_MODEL, api_key,
            )
            draft_key_index = index
            logger.info(f"✅ Gemini draft caption generated using key slot {index + 1}")
            break
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")[:240]
            last_error = RuntimeError(f"HTTP {error.code}: {detail}")
            failed_draft_indices.add(index)
            logger.warning(f"⚠️ Gemini draft key slot {index + 1} failed; next key চেষ্টা হবে")
        except Exception as error:
            last_error = error
            failed_draft_indices.add(index)
            logger.warning(f"⚠️ Gemini draft key slot {index + 1} error; next key চেষ্টা হবে")
    if draft is None:
        raise last_error or RuntimeError("Gemini draft caption failed")

    if len(keys) < 2:
        return draft

    review_prompt = (
        "ছবির সঙ্গে নিচের draft caption মিলিয়ে final channel caption ঠিক করুন। "
        "মূল Bengali quote/আয়াত, প্রয়োজনীয় সূরা-নাম ও নম্বর, হাদিস/reference বা দোয়া রাখুন। "
        "Quran-এর আয়াত বা স্পষ্ট দোয়া হলে Arabic রাখুন; decorative Arabic, logo, title, "
        "অপ্রাসঙ্গিক design credit, summary বা দৃশ্যের বর্ণনা বাদ দিন। "
        "মূল লেখা যতটা স্পষ্ট দেখা যায় ঠিক রাখুন এবং bold অংশে শুধু <b>...</b> marker রাখুন। "
        "সঠিক হলে একই লেখা রাখুন। শুধু ছবির ভেতরের final caption text দিন—কোনো ব্যাখ্যা বা hashtag নয়।\n\n"
        f"DRAFT:\n{draft}"
    )
    # Draft key বাদ দিয়ে পরের key-কে reviewer করা হয়; তৃতীয়/পরের key-ও fallback।
    review_order = [
        i for i in range(len(keys))
        if i != draft_key_index and i not in failed_draft_indices
    ]
    if not review_order:
        return draft
    preferred = 1 if 1 in review_order else review_order[0]
    review_order.remove(preferred)
    review_order.insert(0, preferred)
    for index in review_order:
        try:
            reviewed = _gemini_call_sync(
                image_bytes, mime_type, review_prompt,
                GEMINI_MODEL, keys[index],
            )
            logger.info(f"✅ Gemini caption verified using key slot {index + 1}")
            return reviewed
        except urllib.error.HTTPError as error:
            logger.warning(
                f"⚠️ Gemini review key slot {index + 1} failed; draft রাখা হবে"
            )
        except Exception:
            logger.warning(
                f"⚠️ Gemini review key slot {index + 1} error; draft রাখা হবে"
            )
    return draft


async def generate_image_caption(
    client: Client, message, current_caption: str, channel_config: dict = None
) -> str:
    """Configured channel-এর photo-তে draft+review caption তৈরি করে।"""
    enabled = AI_IMAGE_CAPTION_ENABLED
    if channel_config is not None:
        enabled = channel_config.get("ai_image_caption_enabled", enabled)
    if not enabled or not getattr(message, "photo", None):
        return current_caption
    if AI_IMAGE_CAPTION_ONLY_IF_EMPTY and _caption_has_meaningful_text(current_caption):
        return current_caption
    try:
        media = await client.download_media(message, in_memory=True)
        if media is None:
            raise RuntimeError("image download returned no data")
        image_bytes = media.getvalue() if hasattr(media, "getvalue") else bytes(media)
        generated = await asyncio.to_thread(
            _gemini_caption_pipeline_sync, image_bytes, "image/jpeg"
        )
        logger.info(f"✅ AI image caption generated for message id={message.id}")
        return generated
    except Exception as error:
        logger.warning(
            f"⚠️ AI image caption skipped for message id={message.id}: "
            f"{type(error).__name__}: {error}"
        )
        return current_caption


async def copy_to_target_with_caption(
    client: Client,
    target_channel_id: int,
    source_channel_id: int,
    message,
    caption: str,
    caption_entities=None,
):
    """Target-এ caption এবং নির্বাচিত Telegram formatting entity সহ copy করে।"""
    if getattr(message, "media", None):
        return await client.copy_message(
            chat_id=target_channel_id,
            from_chat_id=source_channel_id,
            message_id=message.id,
            caption=caption,
            caption_entities=caption_entities,
            parse_mode=None,
        )
    return await client.send_message(
        chat_id=target_channel_id,
        text=caption,
        entities=caption_entities,
        parse_mode=None,
    )


async def copy_to_source_with_caption(
    client: Client,
    source_channel_id: int,
    message,
    caption: str,
    caption_entities=None,
):
    """Upstream-এ caption এবং নির্বাচিত Telegram formatting entity সহ copy করে।"""
    if getattr(message, "media", None):
        return await client.copy_message(
            chat_id=source_channel_id,
            from_chat_id=source_channel_id,
            message_id=message.id,
            caption=caption,
            caption_entities=caption_entities,
            parse_mode=None,
        )
    return await client.send_message(
        chat_id=source_channel_id,
        text=caption,
        entities=caption_entities,
        parse_mode=None,
    )


async def delete_previous_friday_target_posts(
    client: Client,
    target_channel_id: int,
    current_friday,
    keep_message_ids=None,
    friday_tag_config: str = FRIDAY_SOURCE_CAPTION_TAGS,
) -> int:
    """
    Target channel থেকে শুধু আজকের আগের দিনের Friday-tagged post মুছে।
    Friday tags exact hashtag হিসেবে মিলবে; আজকের post ও অন্য tag-এর post থাকবে।
    """
    friday_tags = {
        tag.casefold() for tag in parse_tags(friday_tag_config)
    }
    if not friday_tags:
        logger.warning(
            "শুক্রবারের target tag সেট নেই — পুরনো Friday post delete করা হয়নি"
        )
        return 0

    keep_message_ids = set(keep_message_ids or ())
    hashtag_pattern = re.compile(r"(?<![\w])#[\w]+", flags=re.UNICODE)
    old_message_ids = []

    try:
        async for msg in client.get_chat_history(target_channel_id):
            if (
                msg.date is None
                or getattr(msg, "service", False)
                or getattr(msg, "empty", False)
                or msg.id in keep_message_ids
            ):
                continue

            msg_date = msg.date
            if msg_date.tzinfo is None:
                msg_date = pytz.UTC.localize(msg_date)
            if msg_date.astimezone(DHAKA_TZ).date() >= current_friday:
                continue

            text = msg.caption or msg.text or ""
            message_tags = {
                tag.casefold() for tag in hashtag_pattern.findall(text)
            }
            if message_tags & friday_tags:
                old_message_ids.append(msg.id)
    except Exception as scan_err:
        logger.error(
            f"Target-এর পুরনো Friday post খোঁজা যায়নি: "
            f"{type(scan_err).__name__}: {scan_err}"
        )
        return 0

    if not old_message_ids:
        logger.info("Target-এ আগের দিনের কোনো Friday-tagged post পাওয়া যায়নি")
        return 0

    deleted_count = 0
    # Telegram bulk delete-এ ছোট batch ব্যবহার করি; কোনো batch ব্যর্থ হলে
    # বাকি ID-গুলো এককভাবে চেষ্টা করা হবে।
    for start in range(0, len(old_message_ids), 100):
        batch = old_message_ids[start:start + 100]
        try:
            result = await client.delete_messages(target_channel_id, batch)
            deleted_count += int(result or 0)
            logger.info(
                f"Target-এর পুরনো Friday post delete: "
                f"{len(batch)}টি ID, Telegram result={result}"
            )
            continue
        except FloodWait as e:
            logger.warning(f"Friday post delete FloodWait {e.value}s")
            await asyncio.sleep(e.value + 1)
            try:
                result = await client.delete_messages(target_channel_id, batch)
                deleted_count += int(result or 0)
                logger.info(
                    f"FloodWait-এর পর target Friday post delete: "
                    f"{len(batch)}টি ID, Telegram result={result}"
                )
                continue
            except Exception as retry_err:
                logger.warning(
                    f"Batch retry ব্যর্থ; এককভাবে delete চেষ্টা হবে: {retry_err}"
                )
        except Exception as batch_err:
            logger.warning(
                f"Friday post batch delete ব্যর্থ; এককভাবে চেষ্টা হবে: {batch_err}"
            )

        for message_id in batch:
            try:
                result = await client.delete_messages(
                    target_channel_id, message_id
                )
                deleted_count += int(result or 0)
            except FloodWait as e:
                logger.warning(
                    f"একটি Friday post delete FloodWait {e.value}s; অপেক্ষা করে retry"
                )
                await asyncio.sleep(e.value + 1)
                try:
                    result = await client.delete_messages(
                        target_channel_id, message_id
                    )
                    deleted_count += int(result or 0)
                except Exception as retry_err:
                    logger.warning(
                        f"Target message {message_id} delete retry ব্যর্থ: {retry_err}"
                    )
            except (MessageDeleteForbidden, MessageIdInvalid) as delete_err:
                logger.warning(
                    f"Target message {message_id} delete করা যায়নি: {delete_err}"
                )
            except Exception as delete_err:
                logger.warning(
                    f"Target message {message_id} delete ব্যর্থ: {delete_err}"
                )

    logger.info(
        f"Target-এর আগের Friday-tagged post delete সম্পন্ন: "
        f"{deleted_count}/{len(old_message_ids)}"
    )
    return deleted_count


# ── Source fan-out এবং target self-refresh helpers ─────────────────
async def _find_oldest_eligible_message(
    client, chat_id, channel_config, actual_username, known_usernames, is_friday
):
    oldest = None
    async for message in client.get_chat_history(chat_id):
        if (
            message.date is None
            or getattr(message, "service", False)
            or getattr(message, "empty", False)
        ):
            continue
        caption = message.caption or message.text or ""
        if channel_post_is_eligible(
            caption, channel_config, is_friday, actual_username, known_usernames
        ):
            oldest = (message, caption)
    return oldest


async def run_source_fanout():
    """Source-এর oldest post একবারে Source copy, Target 1 ও Target 2-তে দেয়।"""
    now = datetime.now(DHAKA_TZ)
    is_friday = now.weekday() == 4
    client = Client(
        name="source_fanout", api_id=API_ID, api_hash=API_HASH,
        session_string=SESSION_STRING, no_updates=True,
    )
    source_new = None
    copied = 0
    try:
        await client.start()
        source_id = await resolve_channel(client)
        source_chat = await client.get_chat(source_id)
        source_config = {
            "name": "Source", "username": CHANNEL_USERNAME, "id": CHANNEL_ID,
            "is_source": True, "auto_username_tags": True,
            "caption_tags": SOURCE_CAPTION_TAGS,
            "friday_caption_tags": FRIDAY_SOURCE_CAPTION_TAGS,
        }
        source_names = remember_channel_usernames(source_chat, CHANNEL_USERNAME)
        candidate = await _find_oldest_eligible_message(
            client, source_id, source_config,
            getattr(source_chat, "username", None), source_names, is_friday,
        )
        if candidate is None:
            logger.info("ℹ️ Source-এ fan-out করার eligible old post নেই")
            return
        message, caption = candidate
        source_caption, source_entities = channel_caption_payload(
            caption, source_config, is_friday, getattr(source_chat, "username", None)
        )
        source_new = await copy_to_source_with_caption(
            client, source_id, message, source_caption,
            caption_entities=source_entities,
        )
        previous_target_messages = {}
        for target_config in TARGET_CHANNELS:
            try:
                target_chat = await resolve_configured_channel(client, target_config)
                target_names = remember_channel_usernames(
                    target_chat, target_config.get("username")
                )
                previous_target_messages[target_config.get("name")] = (
                    target_chat,
                    await _find_oldest_eligible_message(
                        client, target_chat.id, target_config,
                        getattr(target_chat, "username", None),
                        target_names, is_friday,
                    ),
                )
                target_caption = await generate_image_caption(
                    client, message, caption, channel_config=target_config
                )
                target_text, target_entities = channel_caption_payload(
                    target_caption, target_config, is_friday,
                    getattr(target_chat, "username", None),
                )
                await copy_to_target_with_caption(
                    client, target_chat.id, source_id, source_new,
                    target_text, caption_entities=target_entities,
                )
                previous = previous_target_messages[target_config.get("name")][1]
                if previous is not None:
                    await client.delete_messages(target_chat.id, previous[0].id)
                    logger.info(
                        f"🗑️ {target_config.get('name')} old post deleted: {previous[0].id}"
                    )
                if target_config.get("approval_enabled", False):
                    await approve_target_join_requests(
                        client,
                        target_chat.id,
                        int(target_config.get("join_requests_per_run", JOIN_REQUESTS_PER_RUN)),
                    )
                copied += 1
                logger.info(
                    f"✅ Source old post {message.id} fan-out → {target_config.get('name')}"
                )
            except Exception as target_error:
                logger.error(
                    f"❌ Source fan-out to {target_config.get('name')} failed: {target_error}"
                )
        if copied == len(TARGET_CHANNELS):
            await client.delete_messages(source_id, message.id)
            logger.info(f"🗑️ Source old post deleted after fan-out: {message.id}")
    except Exception as error:
        logger.error(f"❌ Source fan-out failed: {type(error).__name__}: {error}")
    finally:
        try:
            await client.stop()
        except Exception:
            pass


async def run_target_self_refresh(target_index: int):
    """Target-এর own schedule-এ সেই target-এর oldest post নিজ channel-এ refresh করে।"""
    if target_index < 0 or target_index >= len(TARGET_CHANNELS):
        return
    target_config = TARGET_CHANNELS[target_index]
    now = datetime.now(DHAKA_TZ)
    is_friday = now.weekday() == 4
    client = Client(
        name=f"target_self_{target_index}", api_id=API_ID, api_hash=API_HASH,
        session_string=SESSION_STRING, no_updates=True,
    )
    try:
        await client.start()
        target_chat = await resolve_configured_channel(client, target_config)
        names = remember_channel_usernames(
            target_chat, target_config.get("username")
        )
        candidate = await _find_oldest_eligible_message(
            client, target_chat.id, target_config,
            getattr(target_chat, "username", None), names, is_friday,
        )
        if candidate is None:
            logger.info(f"ℹ️ {target_config.get('name')} নিজের old post নেই")
            return
        message, caption = candidate
        caption = await generate_image_caption(
            client, message, caption, channel_config=target_config
        )
        text, entities = channel_caption_payload(
            caption, target_config, is_friday,
            getattr(target_chat, "username", None),
        )
        new_message = await copy_to_target_with_caption(
            client, target_chat.id, target_chat.id, message, text,
            caption_entities=entities,
        )
        await client.delete_messages(target_chat.id, message.id)
        if target_config.get("approval_enabled", False):
            await approve_target_join_requests(
                client,
                target_chat.id,
                int(target_config.get("join_requests_per_run", JOIN_REQUESTS_PER_RUN)),
            )
        logger.info(
            f"✅ {target_config.get('name')} own old post {message.id} refreshed → {new_message.id}"
        )
    except Exception as error:
        logger.error(
            f"❌ {target_config.get('name')} self-refresh failed: "
            f"{type(error).__name__}: {error}"
        )
    finally:
        try:
            await client.stop()
        except Exception:
            pass


# ── Legacy single-edge refresh cycle ────────────────────────────────
async def run_refresh(target_index: int = 0):
    """একটি chain edge চালায়: upstream → target; পুরনো order বজায় থাকে।"""
    if not TARGET_CHANNELS:
        logger.error("❌ TARGET_CHANNELS খালি — কোনো destination configured নেই")
        return
    if target_index < 0 or target_index >= len(TARGET_CHANNELS):
        logger.error(f"❌ ভুল target index: {target_index}")
        return

    now = datetime.now(DHAKA_TZ)
    is_friday = now.weekday() == 4
    target_config = TARGET_CHANNELS[target_index]
    # Both targets independently read from Source; Target 1 never feeds Dawah364.
    upstream_config = {
        "name": "Source", "username": CHANNEL_USERNAME, "id": CHANNEL_ID,
        "is_source": True, "auto_username_tags": True,
        "caption_tags": SOURCE_CAPTION_TAGS,
        "friday_caption_tags": FRIDAY_SOURCE_CAPTION_TAGS,
    }
    target_name = target_config.get("name", f"Target {target_index + 1}")
    logger.info(
        f"\n{'='*56}\n  🔄 Chain refresh: {upstream_config.get('name')} → {target_name}\n"
        f"  ⏰ {now.strftime('%I:%M %p')} (BD) | {'শুক্রবার' if is_friday else now.strftime('%A')}\n"
        f"{'='*56}"
    )

    client = Client(
        name="refresher", api_id=API_ID, api_hash=API_HASH,
        session_string=SESSION_STRING,
        no_updates=True,
    )
    refreshed = 0
    try:
        await client.start()
        me = await client.get_me()
        logger.info(f"🔗 Account: {me.first_name} (@{me.username})")

        upstream_id = await resolve_channel(client)
        upstream_chat = await client.get_chat(upstream_id)
        target_chat = await resolve_configured_channel(client, target_config)
        target_id = target_chat.id
        upstream_usernames = remember_channel_usernames(
            upstream_chat,
            CHANNEL_USERNAME,
        )
        target_usernames = remember_channel_usernames(
            target_chat, target_config.get("username")
        )
        if not getattr(upstream_chat, "username", None):
            logger.warning(
                f"⚠️ {upstream_config.get('name')} channel-এ public username নেই; "
                "automatic #tag/@username তৈরি করা যাবে না"
            )
        if not getattr(target_chat, "username", None):
            logger.warning(
                f"⚠️ {target_name} channel-এ public username নেই; "
                "automatic #tag/@username তৈরি করা যাবে না"
            )

        oldest_candidate = None
        matched_kind = "configured chain tag"
        async for msg in client.get_chat_history(upstream_id):
            if msg.date is None or getattr(msg, "service", False) or getattr(msg, "empty", False):
                continue
            caption = msg.caption or msg.text or ""
            if channel_post_is_eligible(
                caption, upstream_config, is_friday,
                getattr(upstream_chat, "username", None),
                upstream_usernames,
            ):
                oldest_candidate = (msg, caption)

        if oldest_candidate is None:
            logger.info(f"ℹ️ {upstream_config.get('name')} channel-এ উপযুক্ত tagged post নেই")
        else:
            msg, caption = oldest_candidate
            old_id = msg.id
            logger.info(f"🎯 {upstream_config.get('name')} থেকে oldest post id={old_id} নির্বাচিত")
            upstream_new = None
            try:
                # Upstream copy always keeps the upstream channel's own caption.
                # AI is applied separately below only when this target enables it.
                upstream_caption, upstream_entities = channel_caption_payload(
                    caption, upstream_config, is_friday,
                    getattr(upstream_chat, "username", None),
                )
                upstream_new = await copy_to_source_with_caption(
                    client, upstream_id, msg, upstream_caption,
                    caption_entities=upstream_entities,
                )
                logger.info(f"✅ {upstream_config.get('name')} refreshed copy → {upstream_new.id}")
                target_caption = await generate_image_caption(
                    client, msg, caption, channel_config=target_config
                )
                target_caption_text, target_entities = channel_caption_payload(
                    target_caption, target_config, is_friday,
                    getattr(target_chat, "username", None),
                )
                target_new = await copy_to_target_with_caption(
                    client, target_id, upstream_id, msg, target_caption_text,
                    caption_entities=target_entities,
                )
                logger.info(f"✅ {target_name} copy → {target_new.id}")

                if is_friday:
                    friday_tags = target_config.get(
                        "friday_marker_tags", FRIDAY_SOURCE_CAPTION_TAGS
                    )
                    deleted = await delete_previous_friday_target_posts(
                        client, target_id, now.date(),
                        keep_message_ids={target_new.id},
                        friday_tag_config=target_config.get(
                            "friday_marker_tags", FRIDAY_SOURCE_CAPTION_TAGS
                        ),
                    )
                    logger.info(f"🕌 {target_name}: আগের Friday post delete {deleted}টি")
            except Exception as copy_err:
                logger.error(
                    f"❌ {target_name} chain copy ব্যর্থ: {type(copy_err).__name__}: {copy_err!r}; "
                    "upstream পুরনো post delete হবে না"
                )
                if upstream_new is not None:
                    try:
                        await client.delete_messages(upstream_id, upstream_new.id)
                        logger.info(f"↩️ অসম্পূর্ণ upstream copy rollback → {upstream_new.id}")
                    except Exception as rollback_err:
                        logger.error(f"❌ upstream rollback ব্যর্থ: {rollback_err}")
            else:
                await asyncio.sleep(1.5)
                try:
                    await client.delete_messages(upstream_id, old_id)
                    logger.info(f"🗑️ {upstream_config.get('name')} পুরনো post delete → {old_id}")
                except FloodWait as e:
                    await asyncio.sleep(e.value + 1)
                    await client.delete_messages(upstream_id, old_id)
                except Exception as del_err:
                    logger.error(f"❌ upstream পুরনো post delete ব্যর্থ: {del_err}")
                refreshed += 1

        approval_enabled = bool(target_config.get("approval_enabled", False))
        approval_limit = int(target_config.get("join_requests_per_run", JOIN_REQUESTS_PER_RUN))
        if approval_enabled and approval_limit > 0:
            await approve_target_join_requests(client, target_id, approval_limit)
        else:
            logger.info(f"👥 {target_name} join-request approval বন্ধ")
    except FloodWait as e:
        logger.warning(f"⏳ FloodWait {e.value}s — পরবর্তী scheduled run-এ চেষ্টা হবে")
        await asyncio.sleep(e.value)
    except Exception as e:
        logger.error(f"❌ Chain refresh ব্যর্থ ({target_name}): {type(e).__name__}: {e}")
    finally:
        try:
            await client.stop()
        except Exception:
            pass
        logger.info(f"🔌 Account disconnect | {target_name}: {refreshed}টি post chain হয়েছে")


# ── Flask keep-alive (Render free tier) ────────────────────────────
flask_app = Flask(__name__)

@flask_app.route("/")
def home():
    now = datetime.now(DHAKA_TZ).strftime("%Y-%m-%d %I:%M %p")
    chain_rows = [
        f"<li>Source → {config.get('name', f'Target {i + 1}')}</li>"
        for i, config in enumerate(TARGET_CHANNELS)
    ]
    return (
        "<h2>✅ Auto Post Refresher চলছে</h2>"
        f"<p>বাংলাদেশ সময়: <b>{now}</b></p>"
        "<p>Independent chain: Source → each configured target</p>"
        f"<ol>{''.join(chain_rows)}</ol>"
        f"<p>Root schedule: {', '.join(format_schedule(SCHEDULE_TIMES)) or '(নেই)'}</p>"
        f"<p>Friday root schedule: {', '.join(format_schedule(FRIDAY_SCHEDULE_TIMES)) or 'সাধারণ schedule fallback'}</p>"
        "<p>প্রতিটি caption tag pair আকারে যাবে: #Tag , @Tag</p>"
        "<p>Target-এর schedule None হলে প্রথম Target-এর জন্য root schedule ব্যবহৃত হবে।</p>"
    )


def run_flask():
    port = int(os.environ.get("PORT", 8080))
    try:
        flask_app.run(host="0.0.0.0", port=port, use_reloader=False)
    except OSError:
        flask_app.run(host="0.0.0.0", port=8090, use_reloader=False)


# ── Sync wrapper — clock thread থেকে async চালায় ──────────────────
def _run_refresh_sync(target_index: int):
    """একটি chain edge serialized async job হিসেবে চালায়।"""
    logger.info(f"⏰ Chain edge {target_index + 1} scheduled → Refresh শুরু")
    try:
        with _REFRESH_LOCK:
            asyncio.run(run_refresh(target_index))
    except Exception as e:
        logger.error(f"❌ _run_refresh_sync error: {e}")


def _run_source_fanout_sync():
    logger.info("⏰ Source master schedule fired → fan-out শুরু")
    try:
        with _REFRESH_LOCK:
            asyncio.run(run_source_fanout())
    except Exception as e:
        logger.error(f"❌ _run_source_fanout_sync error: {e}")


def _run_target_self_sync(target_index: int):
    logger.info(f"⏰ Target {target_index + 1} self schedule fired → refresh শুরু")
    try:
        with _REFRESH_LOCK:
            asyncio.run(run_target_self_refresh(target_index))
    except Exception as e:
        logger.error(f"❌ _run_target_self_sync error: {e}")


def _clock_scheduler():
    """Source fan-out এবং প্রতিটি target-এর self-refresh schedule পরীক্ষা করে।"""
    fired = _prune_slots(_load_slots())
    fired = _prefill_past_slots(fired)
    now = datetime.now(DHAKA_TZ)
    logger.info(
        f"\n{'='*60}\n  🤖 Auto Post Refresher সক্রিয়\n"
        f"  📅 বাংলাদেশ সময়: {now.strftime('%Y-%m-%d %I:%M %p')}\n"
        f"  🔗 Chain edges: {len(TARGET_CHANNELS)}\n"
        f"  🔁 প্রতি ৫ সেকেন্ডে schedule check (grace {SLOT_GRACE_SECONDS}s)\n"
        f"{'='*60}"
    )
    while True:
        try:
            now = datetime.now(DHAKA_TZ)
            today = now.strftime("%Y-%m-%d")
            if not any(s.split("|", 1)[-1].startswith(today) for s in fired) and fired:
                fired = _prune_slots(fired)
            source_slot = _scheduled_slot_for(now, schedule_for(now))
            if source_slot:
                source_key = f"source|{source_slot}"
                if source_key not in fired:
                    fired.add(source_key)
                    _persist_slot(source_key)
                    Thread(target=_run_source_fanout_sync, daemon=True).start()

            for index in range(len(TARGET_CHANNELS)):
                slot_time = _scheduled_slot_for(now, _edge_schedule(index, now))
                if not slot_time:
                    continue
                slot_key = f"target|{index}|{slot_time}"
                if slot_key in fired:
                    continue
                fired.add(slot_key)
                _persist_slot(slot_key)
                logger.info(
                    f"⏰ {now.strftime('%I:%M:%S %p')} BD — "
                    f"{TARGET_CHANNELS[index].get('name', f'Target {index+1}')} schedule fired"
                )
                Thread(target=_run_target_self_sync, args=(index,), daemon=True).start()
        except Exception as e:
            logger.error(f"❌ clock scheduler error: {e}")
        time.sleep(5)


# ── Main ────────────────────────────────────────────────────────────
def main():
    Thread(target=run_flask, daemon=True).start()
    logger.info("🌐 Keep-alive সার্ভার চালু")

    # Clock scheduler background thread-এ চলবে
    Thread(target=_clock_scheduler, daemon=True).start()

    # Main thread জীবিত রাখা
    try:
        while True:
            time.sleep(60)
            logger.debug(f"💓 alive | {datetime.now(DHAKA_TZ).strftime('%I:%M %p')}")
    except (KeyboardInterrupt, SystemExit):
        logger.info("🛑 Refresher বন্ধ হয়েছে")


if __name__ == "__main__":
    main()
