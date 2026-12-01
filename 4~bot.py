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
    "👌A🌺Q.A🦋b8RN🤣6I55Og🌺fpVNGo6🏵️1vBkZLLdr😬W7TEgFC💔aH08cJ8🌿mVQcD0sgQ🤣",  # Gemini API key 2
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
            ("05:00", "AM"),
            ("09:30", "AM"),
            ("01:45", "AM"),
            ("05:00", "PM"),
        ],
        "friday_schedule_times": [
            ("12:00", "AM"),
            ("08:30", "AM"),
            ("01:15", "PM"),
        ],
        "approval_enabled": True,
        "join_requests_per_run": 80,
    },
    {
        "name": "Target 2",
        "username": "Dawah364",
        "id": -1004329034994,
        "ai_image_caption_enabled": True,
        "auto_username_tags": True,
        "legacy_search_tags": "#Dawah364",
        "schedule_times": [
            ("06:30", "AM"),
            ("11:15", "AM"),
            ("02:30", "AM"),
            ("06:15", "PM"),
        ],
        "friday_schedule_times": [
            ("12:00", "AM"),
            ("08:30", "AM"),
            ("01:15", "PM"),
        ],
        "approval_enabled": True,
        "join_requests_per_run": 80,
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
        cursor
