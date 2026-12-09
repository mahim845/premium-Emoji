# ============================================================
#          BLACK MATRIX TRIBUNAL (BMT)
#      ULTRA-PRO PREMIUM EMOJI & TEXT STUDIO
#           DEVELOPED BY: @Unkonwn_BMT
# ============================================================

import telebot
from telebot import types
from telebot.types import MessageEntity
from telebot.apihelper import ApiTelegramException

import os
import re
import json
import time
import random
import string
import emoji
import logging
import threading
import requests
from flask import Flask, jsonify

# ============================================================
# CONFIGURATION
# ============================================================

BOT_TOKEN = os.environ.get("BOT_TOKEN", "8924698924:AAGTFVRmKO_o4RrQiHOWf8HWwv7FqWn2tVE")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "7276206449"))
PORT = int(os.environ.get("PORT", "10000"))

BOT_NAME = "BMT PREMIUM EMOJI STUDIO"
TEAM_NAME = "BLACK MATRIX TRIBUNAL"
DEVELOPER = "@Unkonwn_BMT"

DEFAULT_FORCE_JOIN_CHANNELS = [
    "@bmt_coder_team"
]

USERS_FILE = "users.json"
POSTS_FILE = "posts.json"
CUSTOM_IDS_FILE = "custom_emojis.json"
SETTINGS_FILE = "studio_settings.json"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode=None)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger("BMT")

# ============================================================
# FLASK KEEP-ALIVE WEB SERVER FOR RENDER DEPLOYMENT
# ============================================================

app = Flask(__name__)


@app.route("/")
def home_health():
    return jsonify({
        "status": "online",
        "bot": BOT_NAME,
        "team": TEAM_NAME,
        "developer": DEVELOPER
    }), 200


@app.route("/health")
def health_check():
    return "OK", 200


def run_flask_server():
    try:
        app.run(host="0.0.0.0", port=PORT, debug=False, use_reloader=False)
    except Exception as e:
        logger.error("Flask server error: %s", e)


def start_flask_thread():
    server_thread = threading.Thread(target=run_flask_server, name="BMT-Flask-Server", daemon=True)
    server_thread.start()
    logger.info("Flask keep-alive server started on port %s", PORT)


# ============================================================
# MASSIVE PREMIUM EMOJI ID POOL & 1:1 EXACT MAPPING DATABASE
# ============================================================

ALL_PREMIUM_IDS = [
    "6100639476441161711", "6102462664288509137", "6100199534351097095", "6102926404792360795",
    "6100409966273764915", "6100430105375415737", "6102470558438400435", "6100451820730064687",
    "6102638599033858630", "6100179369479642954", "6100485115316542792", "6102661242101440205",
    "6102592514034770678", "6102475626499808862", "6102863908723236868", "6102510630483271620",
    "6282589525348720171", "6055377380204092112", "6055551219005398825", "6055181976371994390",
    "6055481009175010794", "6055484548228062462", "6055202102588742236", "6055450347403484860",
    "6055228576767155521", "6055183995006623379", "6337009415278828759", "6336756235546663929",
    "6334772471757020134", "6336732269629153634", "6336833407519038409", "6337048276142924106",
    "6337018975876030803", "6336608132189395373", "6336797785060286399", "6336685231147326793",
    "6336907611669011898", "6336988189550451848", "6337098578799893838", "6336808092981796477",
    "6337020083977592163", "6337112997005107243", "6337051755066433311", "6336835907190004485",
    "6336618976981818626", "6336857218817728795", "6336974471424908889", "6337125748763008448",
    "6337098338281725706", "6336962978092425393", "6336633214798404108", "6337019139084786234",
    "6337035356881296575", "6337026908680625329", "6336690569791676356", "6337106906741480828",
    "6337072645787361389", "6336720729052027967", "6336670885956557643", "6337113894653271580",
    "6334488003188105980", "6336721798498884548", "6336799284003873851", "6337112129421713282",
    "6336599202952388231", "6336755629956275338", "6334702021408465964", "6337109865973948062",
    "6336708763273142215", "6337083451925078342", "6336930400765484501", "6334788126912815244",
    "6337059606266651217", "6336812005697002754", "6336813629194640485", "6337085796977221633",
    "6336663202260065128", "6334324468013341494", "6337047855236129713", "6336782885818742144",
    "6336664645369076808", "6336910583786383660", "6336862179504954500", "6336697226990985005",
    "6336772620846899242", "6337033209397649451", "6336861449360514102", "6336573617832206335",
    "6337055242579876765", "6336789422758960593", "6336781331040577785", "6336603218746810844",
    "6337123072998383823", "6336894825551371014", "6334681658968513467", "6336799919659031563",
    "6336707603631972035", "6336874467406389346", "6336756411640323933", "6336608037700115865",
    "6336613247495445753", "6336973539417007164", "6336931040715612818", "6336653869296132233",
    "6336836572909938734", "6336798231736885254", "6336813951317187443", "6336866435817545002",
    "6336662845777780692", "6336580455420141312", "6336750437340816001", "6336677470141422007",
    "6337078718871117522", "6336931345658289868", "6336935322798005307", "6336646834139700626",
    "6337010179783007229", "6336618208182673162", "6336580975111184057", "6336957184181543528",
    "6336991256157101601", "6336655355354815762", "6336795865209904645", "6337054177427988529",
    "6336855354801921798", "6336878444546105899", "6336861037043654967", "6336662472115626382",
    "6337093386184432717", "6336637947852365586", "6336876696494417749", "6334678278829252492",
    "6337087411884923105", "6336989731443711607", "6336882614959349480", "6336886055228153516",
    "6336797591786757523", "6336674519498890396", "6336856849450540332", "6337048379222138619",
    "6336816932024491505", "6336672814396874442", "6336835035311644293", "6336668004033504924",
    "6336682357814205676", "6336764563488252026", "6337100812182887680", "6336575056646249129",
    "6336698133229082903", "6336674562448563935", "6084783054184778059", "6082360830068788555"
]

EXACT_EMOJI_MAP = {
    "😀": "6100639476441161711", "😃": "6102462664288509137", "😄": "6100199534351097095",
    "😁": "6102926404792360795", "😆": "6100409966273764915", "😅": "6100430105375415737",
    "😂": "6102470558438400435", "🤣": "6100451820730064687", "🥲": "6102638599033858630",
    "☺️": "6100179369479642954", "😊": "6102638599033858630", "😇": "6100179369479642954",
    "🙂": "6100485115316542792", "🙃": "6102661242101440205", "😉": "6102661242101440205",
    "😌": "6100485115316542792", "😍": "6102592514034770678", "🥰": "6102475626499808862",
    "😘": "6102863908723236868", "😗": "6102863908723236868", "😙": "6102863908723236868",
    "😚": "6102863908723236868", "😋": "6102510630483271620", "😛": "6102510630483271620",
    "😝": "6102510630483271620", "😜": "6102510630483271620", "🤪": "6282589525348720171",
    "🤨": "6336833407519038409", "🧐": "6336833407519038409", "🤓": "6336857218817728795",
    "😎": "6102510630483271620", "🥸": "6336808092981796477", "🤩": "6282589525348720171",
    "🥳": "6055377380204092112", "😏": "6055551219005398825", "😒": "6055181976371994390",
    "😞": "6055481009175010794", "😔": "6055481009175010794", "😟": "6055484548228062462",
    "😕": "6055181976371994390", "🙁": "6055481009175010794", "☹️": "6055481009175010794",
    "😣": "6055484548228062462", "😖": "6055484548228062462", "😫": "6055202102588742236",
    "😩": "6055202102588742236", "🥺": "6055484548228062462", "😢": "6055484548228062462",
    "😭": "6055202102588742236", "😤": "6055450347403484860", "😠": "6055228576767155521",
    "😡": "6055228576767155521", "🤬": "6055183995006623379", "🤯": "6337009415278828759",
    "😳": "6336756235546663929", "🥵": "6334772471757020134", "🥶": "6336732269629153634",
    "😱": "6336756235546663929", "😨": "6336756235546663929", "😰": "6336732269629153634",
    "😥": "6055484548228062462", "😓": "6055484548228062462", "🤗": "6336797785060286399",
    "🤔": "6336833407519038409", "🫣": "6337018975876030803", "🤭": "6337018975876030803",
    "🫢": "6337018975876030803", "🫡": "6336608132189395373", "🤫": "6337048276142924106",
    "🫠": "6334772471757020134", "🤥": "6337020083977592163", "😶": "6337048276142924106",
    "😐": "6055181976371994390", "😑": "6055181976371994390", "😬": "6336732269629153634",
    "🙄": "6055551219005398825", "😯": "6336756235546663929", "😦": "6336756235546663929",
    "😧": "6336756235546663929", "😮": "6336756235546663929", "😲": "6336756235546663929",
    "🥱": "6336685231147326793", "😴": "6336685231147326793", "🤤": "6336907611669011898",
    "😪": "6336685231147326793", "😵": "6337009415278828759", "🤐": "6337048276142924106",
    "🥴": "6336907611669011898", "🤢": "6336988189550451848", "🤮": "6336988189550451848",
    "🤧": "6337098578799893838", "😷": "6337098578799893838", "🤒": "6334772471757020134",
    "🤕": "6337098578799893838", "🤑": "6336613247495445753", "🤠": "6336808092981796477",
    "😈": "6336974471424908889", "👿": "6337125748763008448", "👹": "6337125748763008448",
    "👺": "6336974471424908889", "🤡": "6337020083977592163", "💩": "6336988189550451848",
    "👻": "6337112997005107243", "💀": "6337051755066433311", "☠️": "6336835907190004485",
    "👽": "6336618976981818626", "👾": "6336876696494417749", "🤖": "6336857218817728795",
    "🎃": "6336974471424908889",
    "❤️": "6337098338281725706", "🩷": "6337112129421713282", "🧡": "6336962978092425393",
    "💛": "6336633214798404108", "💚": "6337019139084786234", "💙": "6337035356881296575",
    "🩵": "6337035356881296575", "💜": "6337026908680625329", "🤎": "6337072645787361389",
    "🖤": "6336690569791676356", "🩶": "6337106906741480828", "🤍": "6337106906741480828",
    "💔": "6336720729052027967", "❤️‍🔥": "6336910583786383660", "❤️‍🩹": "6336670885956557643",
    "❣️": "6336670885956557643", "💕": "6337113894653271580", "💞": "6334488003188105980",
    "💓": "6336721798498884548", "💗": "6336799284003873851", "💖": "6337112129421713282",
    "💘": "6336599202952388231", "💝": "6336755629956275338", "💟": "6337026908680625329",
    "💋": "6102863908723236868", "💌": "6336755629956275338", "💐": "6336575056646249129",
    "👋": "6336663202260065128", "🤚": "6336663202260065128", "🖐️": "6336663202260065128",
    "✋": "6336663202260065128", "🖖": "6336812005697002754", "🫱": "6334324468013341494",
    "🫲": "6334324468013341494", "🫳": "6336708763273142215", "🫴": "6336708763273142215",
    "👌": "6336708763273142215", "🤌": "6337083451925078342", "🤏": "6336708763273142215",
    "✌️": "6336930400765484501", "🤞": "6334788126912815244", "🫰": "6336755629956275338",
    "🤟": "6337059606266651217", "🤘": "6336812005697002754", "🤙": "6336813629194640485",
    "👈": "6336708763273142215", "👉": "6336708763273142215", "👆": "6336708763273142215",
    "🖕": "6055183995006623379", "👇": "6336708763273142215", "☝️": "6336708763273142215",
    "🫵": "6336708763273142215", "👍": "6334702021408465964", "👎": "6337109865973948062",
    "✊": "6336664645369076808", "👊": "6336664645369076808", "🤛": "6336664645369076808",
    "🤜": "6336664645369076808", "👏": "6337085796977221633", "🙌": "6336663202260065128",
    "🫶": "6337112129421713282", "👐": "6336663202260065128", "🤲": "6337047855236129713",
    "🤝": "6334324468013341494", "🙏": "6337047855236129713", "✍️": "6336856849450540332",
    "💅": "6336674519498890396", "🤳": "6337093386184432717", "💪": "6336782885818742144",
    "🔥": "6336910583786383660", "⚡": "6336756235546663929", "✨": "6337009415278828759",
    "⭐": "6336646834139700626", "🌟": "6336862179504954500", "💫": "6336697226990985005",
    "💥": "6336772620846899242", "💯": "6336789422758960593", "✅": "6336861449360514102",
    "☑️": "6336861449360514102", "✔️": "6336861449360514102", "❌": "6337033209397649451",
    "❎": "6337033209397649451", "⚠️": "6336573617832206335", "🚫": "6337055242579876765",
    "⛔": "6337055242579876765", "🛑": "6337055242579876765", "🚀": "6336674562448563935",
    "🛸": "6336618976981818626", "📢": "6336698133229082903", "📣": "6336781331040577785",
    "🔔": "6336603218746810844", "🔕": "6337123072998383823", "💎": "6336894825551371014",
    "👑": "6334681658968513467", "🏆": "6336799919659031563", "🥇": "6336799919659031563",
    "🥈": "6336799919659031563", "🥉": "6336799919659031563", "🏅": "6336799919659031563",
    "🎖️": "6336799919659031563", "🎯": "6336707603631972035", "🎲": "6336876696494417749",
    "🎰": "6336876696494417749", "🎉": "6336874467406389346", "🎊": "6336756411640323933",
    "🎁": "6336608037700115865", "🎈": "6336874467406389346", "🎀": "6336608037700115865",
    "💰": "6336613247495445753", "💵": "6336973539417007164", "💴": "6336973539417007164",
    "💶": "6336973539417007164", "💷": "6336973539417007164", "💸": "6336931040715612818",
    "💳": "6336613247495445753", "🪙": "6336613247495445753", "🔒": "6336653869296132233",
    "🔓": "6336836572909938734", "🔏": "6336653869296132233", "🔐": "6336653869296132233",
    "🔑": "6336798231736885254", "🗝️": "6336798231736885254", "🛠": "6336813951317187443",
    "🛠️": "6336813951317187443", "⚙️": "6336866435817545002", "🔧": "6336813951317187443",
    "🔨": "6336813951317187443", "⚔️": "6336816932024491505", "🛡️": "6336816932024491505",
    "🔗": "6336662845777780692", "⛓️": "6336662845777780692", "📝": "6336580455420141312",
    "📄": "6336580455420141312", "📃": "6336580455420141312", "📑": "6336580455420141312",
    "📊": "6336750437340816001", "📈": "6336677470141422007", "📉": "6337078718871117522",
    "📌": "6336931345658289868", "📍": "6336935322798005307", "📎": "6336662845777780692",
    "🔍": "6337010179783007229", "🔎": "6337010179783007229", "💡": "6336618208182673162",
    "🔦": "6336618208182673162", "⏳": "6336580975111184057", "⌛": "6336580975111184057",
    "⏰": "6336957184181543528", "⏱️": "6336957184181543528", "⏲️": "6336957184181543528",
    "🔄": "6336991256157101601", "🔁": "6336991256157101601", "🔂": "6336991256157101601",
    "♻️": "6336991256157101601", "➕": "6336655355354815762", "➖": "6336795865209904645",
    "❓": "6337054177427988529", "❔": "6337054177427988529", "❗": "6336855354801921798",
    "❕": "6336855354801921798", "‼️": "6336855354801921798", "⁉️": "6337054177427988529",
    "👥": "6336878444546105899", "👤": "6336861037043654967", "🌐": "6336662472115626382",
    "🌍": "6336662472115626382", "🌎": "6336662472115626382", "🌏": "6336662472115626382",
    "📱": "6337093386184432717", "📲": "6337093386184432717", "💻": "6336637947852365586",
    "🖥️": "6336637947852365586", "⌨️": "6336637947852365586", "🎮": "6336876696494417749",
    "🕹️": "6336876696494417749", "🎵": "6334678278829252492", "🎶": "6337087411884923105",
    "🎧": "6334678278829252492", "🎤": "6336781331040577785", "📸": "6336989731443711607",
    "📷": "6336989731443711607", "📹": "6336882614959349480", "🎬": "6336882614959349480",
    "🆔": "6336886055228153516", "🔘": "6336797591786757523", "🔴": "6337098338281725706",
    "🟠": "6336962978092425393", "🟡": "6336633214798404108", "🟢": "6337019139084786234",
    "🔵": "6337035356881296575", "🟣": "6337026908680625329", "⚫": "6336690569791676356",
    "⚪": "6337106906741480828", "🎨": "6336674519498890396", "🏠": "6337048379222138619",
    "🏡": "6337048379222138619", "📦": "6336672814396874442", "📤": "6336835035311644293",
    "📥": "6336668004033504924", "🔮": "6336682357814205676", "🧿": "6336764563488252026",
    "🍀": "6337100812182887680", "🌹": "6336575056646249129", "🌸": "6336575056646249129",
    "🌺": "6336575056646249129", "🌻": "6336862179504954500", "🦋": "6336646834139700626",
    "🐉": "6336910583786383660", "🦅": "6336674562448563935", "🐺": "6336833407519038409",
    "🦁": "6334681658968513467", "🐯": "6336799919659031563", "🐍": "6336707603631972035",
    "☀️": "6336862179504954500", "🌙": "6336697226990985005", "🌈": "6336874467406389346",
    "❄️": "6336732269629153634", "💧": "6337035356881296575", "🌊": "6337026908680625329",
    "🍎": "6337098338281725706", "🍕": "6336962978092425393", "🍔": "6336633214798404108",
    "☕": "6336618208182673162", "🍺": "6336613247495445753", "🥂": "6336756411640323933"
}

EMOJI_VAULT_CATEGORIES = {
    "badges": {
        "title": "VIP & VERIFIED BADGES",
        "icon": "💎",
        "items": [
            ("👑 Crown VIP", "6334681658968513467"),
            ("💎 Diamond Pro", "6336894825551371014"),
            ("✅ Verified Check", "6336861449360514102"),
            ("🏆 Champion Trophy", "6336799919659031563"),
            ("⚡ Lightning Bolt", "6336756235546663929"),
            ("🔥 Blazing Fire", "6336910583786383660"),
            ("🚀 Rocket Launch", "6336674562448563935"),
            ("💯 100 Score", "6336789422758960593")
        ]
    },
    "hearts": {
        "title": "ANIMATED HEARTS PACK",
        "icon": "❤️",
        "items": [
            ("❤️ Red Heart", "6337098338281725706"),
            ("💖 Sparkling Heart", "6337112129421713282"),
            ("💜 Purple Heart", "6337026908680625329"),
            ("💙 Blue Heart", "6337035356881296575"),
            ("💚 Green Heart", "6337019139084786234"),
            ("🖤 Black Heart", "6336690569791676356"),
            ("🧡 Orange Heart", "6336962978092425393"),
            ("💛 Yellow Heart", "6336633214798404108")
        ]
    },
    "cyber": {
        "title": "CYBER, TECH & GAMING",
        "icon": "👾",
        "items": [
            ("👾 Space Invader", "6336876696494417749"),
            ("🤖 Cyber Bot", "6336857218817728795"),
            ("👽 Alien Entity", "6336618976981818626"),
            ("💻 Hacker Terminal", "6336637947852365586"),
            ("🔮 Crystal Orb", "6336682357814205676"),
            ("🧿 Evil Eye", "6336764563488252026"),
            ("⚔️ Crossed Swords", "6336816932024491505"),
            ("💀 Skull Matrix", "6337051755066433311")
        ]
    },
    "ui": {
        "title": "CHANNEL & UI SYMBOLS",
        "icon": "📢",
        "items": [
            ("📢 Megaphone", "6336698133229082903"),
            ("🔔 Alert Bell", "6336603218746810844"),
            ("📌 Red Pin", "6336931345658289868"),
            ("🔒 Security Lock", "6336653869296132233"),
            ("🔑 Master Key", "6336798231736885254"),
            ("💰 Money Bag", "6336613247495445753"),
            ("🎁 Mystery Gift", "6336608037700115865"),
            ("✨ Magic Sparkles", "6337009415278828759")
        ]
    }
}

# ============================================================
# STORAGE ENGINE (THREAD-SAFE)
# ============================================================

storage_lock = threading.RLock()


def load_json(filename, default):
    try:
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception as e:
        logger.error("Storage read error %s: %s", filename, e)
    return default


def save_json(filename, data):
    with storage_lock:
        temp_file = filename + ".tmp"
        try:
            with open(temp_file, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            os.replace(temp_file, filename)
        except Exception as e:
            logger.error("Storage write error %s: %s", filename, e)
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except OSError:
                pass


registered_users = set(int(x) for x in load_json(USERS_FILE, []))
posts_db = load_json(POSTS_FILE, {})
custom_emoji_overrides = load_json(CUSTOM_IDS_FILE, {})
studio_settings = load_json(
    SETTINGS_FILE,
    {
        "maintenance_mode": False,
        "maintenance_reason": "BMT Studio is undergoing scheduled upgrades. Please check back shortly!",
        "force_join_channels": list(DEFAULT_FORCE_JOIN_CHANNELS),
        "banned_users": [],
        "welcome_video_link": ""
    }
)

studio_settings.setdefault("maintenance_mode", False)
studio_settings.setdefault("maintenance_reason", "BMT Studio is undergoing scheduled upgrades. Please check back shortly!")
studio_settings.setdefault("force_join_channels", list(DEFAULT_FORCE_JOIN_CHANNELS))
studio_settings.setdefault("banned_users", [])
studio_settings.setdefault("welcome_video_link", "")

conv_cache = {}
BOT_USERNAME_CACHE = None

EXACT_EMOJI_MAP.update(custom_emoji_overrides)
for cid in custom_emoji_overrides.values():
    if cid not in ALL_PREMIUM_IDS:
        ALL_PREMIUM_IDS.append(cid)


def save_users():
    save_json(USERS_FILE, sorted(registered_users))


def save_posts():
    save_json(POSTS_FILE, posts_db)


def save_custom_overrides():
    save_json(CUSTOM_IDS_FILE, custom_emoji_overrides)


def save_settings():
    save_json(SETTINGS_FILE, studio_settings)


def register_user(user_id):
    if user_id not in registered_users:
        registered_users.add(user_id)
        save_users()


def get_force_join_channels():
    return list(studio_settings.get("force_join_channels", []))


def get_banned_users():
    return set(int(x) for x in studio_settings.get("banned_users", []))


def is_user_banned(user_id):
    if user_id == ADMIN_ID:
        return False
    return int(user_id) in get_banned_users()


def is_maintenance_active():
    return bool(studio_settings.get("maintenance_mode", False))


def get_bot_username():
    global BOT_USERNAME_CACHE
    if BOT_USERNAME_CACHE:
        return BOT_USERNAME_CACHE
    try:
        me = bot.get_me()
        BOT_USERNAME_CACHE = me.username or "Bot"
    except Exception:
        BOT_USERNAME_CACHE = "Bot"
    return BOT_USERNAME_CACHE


def parse_emoji_mapping_lines(raw_text):
    parsed = []
    for line in (raw_text or "").splitlines():
        line = line.strip()
        if not line:
            continue
        match = re.match(r"^(.+?)\s*[-–—:=→➜]+\s*(\d{10,25})$", line)
        if not match:
            return None
        emj_part, cid_part = match.group(1).strip(), match.group(2).strip()
        if not emj_part or not cid_part:
            return None
        parsed.append((emj_part, cid_part))
    return parsed if parsed else None


# ============================================================
# EXACT EMOJI RESOLVER, [ID] PARSER & UTF-16 ENTITY ENGINE
# ============================================================

BRACKET_ID_PATTERN = re.compile(r"\[(\d{15,22})\]")


def normalize_emoji(raw_emoji):
    if raw_emoji in EXACT_EMOJI_MAP:
        return raw_emoji
    stripped = re.sub(r"[\ufe0f\U0001f3fb-\U0001f3ff]", "", raw_emoji)
    if stripped in EXACT_EMOJI_MAP:
        return stripped
    if stripped + "\ufe0f" in EXACT_EMOJI_MAP:
        return stripped + "\ufe0f"
    return raw_emoji


def resolve_exact_premium_id(raw_emoji, reroll=False):
    if reroll:
        return random.choice(ALL_PREMIUM_IDS)
    norm = normalize_emoji(raw_emoji)
    if norm in EXACT_EMOJI_MAP:
        return EXACT_EMOJI_MAP[norm]
    idx = sum(ord(c) for c in norm) % len(ALL_PREMIUM_IDS)
    return ALL_PREMIUM_IDS[idx]


def utf16_len(text):
    return len(text.encode("utf-16-le")) // 2


def parse_bracket_id_text(raw_text, placeholder_emoji="⭐"):
    """
    Converts inline [6084783054184778059]hello [6082360830068788555] tags into
    rendered text with custom_emoji entities at exact UTF-16 offsets.
    """
    out_parts = []
    entities = []
    last_end = 0
    current_u16 = 0

    for m in BRACKET_ID_PATTERN.finditer(raw_text):
        prefix = raw_text[last_end:m.start()]
        if prefix:
            out_parts.append(prefix)
            current_u16 += utf16_len(prefix)

        cid = m.group(1)
        out_parts.append(placeholder_emoji)
        entities.append(MessageEntity(
            type="custom_emoji",
            offset=current_u16,
            length=utf16_len(placeholder_emoji),
            custom_emoji_id=str(cid)
        ))
        current_u16 += utf16_len(placeholder_emoji)
        last_end = m.end()

    tail = raw_text[last_end:]
    if tail:
        out_parts.append(tail)

    return "".join(out_parts), entities


def build_bot_entities(text, bold_lines=None, code_words=None, quote_blocks=None):
    entities = []

    for match in emoji.emoji_list(text):
        start_py = match["match_start"]
        end_py = match["match_end"]
        raw_emoji = text[start_py:end_py]

        entities.append(MessageEntity(
            type="custom_emoji",
            offset=utf16_len(text[:start_py]),
            length=utf16_len(raw_emoji),
            custom_emoji_id=str(resolve_exact_premium_id(raw_emoji))
        ))

    if bold_lines:
        for line in bold_lines:
            idx = text.find(line)
            if idx != -1:
                entities.append(MessageEntity(
                    type="bold",
                    offset=utf16_len(text[:idx]),
                    length=utf16_len(line)
                ))

    if code_words:
        for word in code_words:
            word = str(word)
            idx = text.find(word)
            if idx != -1:
                entities.append(MessageEntity(
                    type="code",
                    offset=utf16_len(text[:idx]),
                    length=utf16_len(word)
                ))

    if quote_blocks:
        for qblock in quote_blocks:
            idx = text.find(qblock)
            if idx != -1:
                entities.append(MessageEntity(
                    type="blockquote",
                    offset=utf16_len(text[:idx]),
                    length=utf16_len(qblock)
                ))

    entities.sort(key=lambda e: (e.offset, -e.length))
    return entities or None


# ============================================================
# DIRECT TELEGRAM API SEND / EDIT WRAPPERS (COLORFUL BUTTONS)
# ============================================================

def send_pro_message(
    chat_id,
    text,
    bold_lines=None,
    code_words=None,
    quote_blocks=None,
    reply_markup=None,
    extra_entities=None
):
    entities = build_bot_entities(
        text,
        bold_lines=bold_lines,
        code_words=code_words,
        quote_blocks=quote_blocks
    ) or []

    if extra_entities:
        entities.extend(extra_entities)
        entities.sort(key=lambda e: (e.offset, -e.length))

    payload = {
        "chat_id": chat_id,
        "text": text
    }
    if entities:
        payload["entities"] = [e.to_dict() if hasattr(e, "to_dict") else e for e in entities]
    if reply_markup:
        payload["reply_markup"] = reply_markup

    try:
        resp = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json=payload,
            timeout=15
        )
        data = resp.json()
        if data.get("ok"):
            return types.Message.de_json(data["result"])
        logger.warning("Colored API fallback triggered: %s", data)
    except Exception as e:
        logger.warning("Direct API send failed: %s", e)

    return bot.send_message(
        chat_id=chat_id,
        text=text,
        entities=entities or None
    )


def edit_pro_message(
    chat_id,
    message_id,
    text,
    bold_lines=None,
    code_words=None,
    quote_blocks=None,
    reply_markup=None
):
    entities = build_bot_entities(
        text,
        bold_lines=bold_lines,
        code_words=code_words,
        quote_blocks=quote_blocks
    )

    payload = {
        "chat_id": chat_id,
        "message_id": message_id,
        "text": text
    }
    if entities:
        payload["entities"] = [e.to_dict() for e in entities]
    if reply_markup:
        payload["reply_markup"] = reply_markup

    try:
        resp = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageText",
            json=payload,
            timeout=15
        )
        data = resp.json()
        if data.get("ok"):
            return True
    except Exception as e:
        logger.warning("edit_pro_message API warning: %s", e)

    send_pro_message(
        chat_id,
        text,
        bold_lines=bold_lines,
        code_words=code_words,
        quote_blocks=quote_blocks,
        reply_markup=reply_markup
    )
    return False


# ============================================================
# COLORFUL BOTTOM REPLY KEYBOARD & INLINE KEYBOARDS
# ============================================================

BTN_NORMAL_TO_PREM = "NORMAL TO PREMIUM"
BTN_ID_TO_PREM = "ID TO PREMIUM"
BTN_TEXT_FORMATTER = "TEXT FORMATTER"
BTN_MAKE_POST = "MAKE PRO POST"
BTN_EMOJI_VAULT = "EMOJI VAULT"
BTN_EXTRA_TOOLS = "MORE TOOLS"
BTN_MY_PROFILE = "MY PROFILE"
BTN_ADMIN_PANEL = "ADMIN PANEL"

ALL_BOTTOM_BUTTONS = {
    BTN_NORMAL_TO_PREM,
    BTN_ID_TO_PREM,
    BTN_TEXT_FORMATTER,
    BTN_MAKE_POST,
    BTN_EMOJI_VAULT,
    BTN_EXTRA_TOOLS,
    BTN_MY_PROFILE,
    BTN_ADMIN_PANEL
}


def bottom_reply_keyboard(user_id):
    rows = [
        [
            {
                "text": BTN_NORMAL_TO_PREM,
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["⚡"]
            },
            {
                "text": BTN_ID_TO_PREM,
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🆔"]
            }
        ],
        [
            {
                "text": BTN_TEXT_FORMATTER,
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✍️"]
            },
            {
                "text": BTN_MAKE_POST,
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📝"]
            }
        ],
        [
            {
                "text": BTN_EMOJI_VAULT,
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["💎"]
            },
            {
                "text": BTN_EXTRA_TOOLS,
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✨"]
            }
        ],
        [
            {
                "text": BTN_MY_PROFILE,
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📊"]
            }
        ]
    ]

    if user_id == ADMIN_ID:
        rows[3].append({
            "text": BTN_ADMIN_PANEL,
            "style": "danger",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["🛠"]
        })

    return {
        "keyboard": rows,
        "resize_keyboard": True,
        "is_persistent": True
    }


def back_to_home_keyboard(extra_rows=None):
    rows = list(extra_rows) if extra_rows else []
    rows.append([
        {
            "text": "MAIN DASHBOARD",
            "callback_data": "go_home",
            "style": "danger",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["🏠"]
        }
    ])
    return {"inline_keyboard": rows}


def force_join_markup():
    rows = []
    for channel in get_force_join_channels():
        username = channel.replace("@", "").replace("https://t.me/", "").strip().strip("/")
        rows.append([{
            "text": f"JOIN @{username.upper()}",
            "url": f"https://t.me/{username}",
            "style": "primary",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["📢"]
        }])

    rows.append([{
        "text": "VERIFY & UNLOCK STUDIO",
        "callback_data": "check_join",
        "style": "success",
        "icon_custom_emoji_id": EXACT_EMOJI_MAP["✅"]
    }])
    return {"inline_keyboard": rows}


def admin_panel_keyboard():
    maint_active = is_maintenance_active()
    maint_label = "MAINTENANCE: ON (TURN OFF)" if maint_active else "MAINTENANCE: OFF (TURN ON)"
    maint_style = "danger" if maint_active else "success"

    return {
        "inline_keyboard": [
            [
                {
                    "text": "LIVE TELEMETRY",
                    "callback_data": "admin_status",
                    "style": "primary",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["📊"]
                },
                {
                    "text": "GLOBAL BROADCAST",
                    "callback_data": "admin_broadcast",
                    "style": "danger",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["📢"]
                }
            ],
            [
                {
                    "text": "FORCE JOIN CHANNELS",
                    "callback_data": "admin_fsub",
                    "style": "primary",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["🔐"]
                },
                {
                    "text": "WELCOME VIDEO LINK",
                    "callback_data": "admin_welcome_vid",
                    "style": "success",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["🎬"]
                }
            ],
            [
                {
                    "text": "BAN USER",
                    "callback_data": "admin_ban_user",
                    "style": "danger",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
                },
                {
                    "text": "UNBAN USER",
                    "callback_data": "admin_unban_user",
                    "style": "success",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["✅"]
                }
            ],
            [
                {
                    "text": "USER LOOKUP",
                    "callback_data": "admin_user_lookup",
                    "style": "primary",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["🔍"]
                },
                {
                    "text": "BANNED USERS LIST",
                    "callback_data": "admin_ban_list",
                    "style": "danger",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["👥"]
                }
            ],
            [
                {
                    "text": maint_label,
                    "callback_data": "admin_toggle_maint",
                    "style": maint_style,
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["⚙️"]
                }
            ],
            [
                {
                    "text": "ADD EMOJI MAPPING",
                    "callback_data": "admin_addemoji",
                    "style": "success",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["➕"]
                },
                {
                    "text": "EXPORT USERS DB",
                    "callback_data": "admin_export",
                    "style": "primary",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["📦"]
                }
            ],
            [
                {
                    "text": "MAIN DASHBOARD",
                    "callback_data": "go_home",
                    "style": "danger",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["🏠"]
                }
            ]
        ]
    }


# ============================================================
# USER TEXT & EMOJI PROCESSING + REROLL ENGINE
# ============================================================

def convert_raw_text_and_entities(input_text, original_entities=None, forced_style=None, reroll=False):
    """
    Converts both inline [emoji_id] tags AND standard Unicode emojis into
    animated Telegram custom_emoji entities, preserves formatting entities,
    and optionally wraps the entire output in a chosen rich text style.
    """
    original_entities = original_entities or []
    emoji_matches = emoji.emoji_list(input_text)

    old_py_to_utf16 = [0]
    for char in input_text:
        old_py_to_utf16.append(old_py_to_utf16[-1] + utf16_len(char))

    emoji_by_start = {item["match_start"]: item for item in emoji_matches}
    bracket_by_start = {m.start(): m for m in BRACKET_ID_PATTERN.finditer(input_text)}

    final_text = []
    new_entities = []
    offset_map = {}

    old_index = 0
    new_offset = 0

    while old_index < len(input_text):
        offset_map[old_py_to_utf16[old_index]] = new_offset

        b_match = bracket_by_start.get(old_index)
        if b_match:
            cid = b_match.group(1)
            placeholder = "⭐"
            new_entities.append(MessageEntity(
                type="custom_emoji",
                offset=new_offset,
                length=utf16_len(placeholder),
                custom_emoji_id=str(cid)
            ))
            final_text.append(placeholder)
            new_offset += utf16_len(placeholder)
            old_index = b_match.end()
            continue

        match = emoji_by_start.get(old_index)
        if match:
            start = match["match_start"]
            end = match["match_end"]
            raw_emoji = input_text[start:end]

            custom_id = resolve_exact_premium_id(raw_emoji, reroll=reroll)

            new_entities.append(MessageEntity(
                type="custom_emoji",
                offset=new_offset,
                length=utf16_len(raw_emoji),
                custom_emoji_id=str(custom_id)
            ))

            final_text.append(raw_emoji)
            new_offset += utf16_len(raw_emoji)
            old_index = end
            continue

        char = input_text[old_index]
        final_text.append(char)
        new_offset += utf16_len(char)
        old_index += 1

    offset_map[old_py_to_utf16[-1]] = new_offset
    converted_text = "".join(final_text)

    for ent in original_entities:
        ent_type = ent.type if hasattr(ent, "type") else ent.get("type")
        if ent_type == "custom_emoji":
            continue
        ent_off = ent.offset if hasattr(ent, "offset") else ent.get("offset")
        ent_len = ent.length if hasattr(ent, "length") else ent.get("length")

        start = offset_map.get(ent_off)
        end = offset_map.get(ent_off + ent_len)
        if start is None or end is None or end <= start:
            continue

        try:
            kwargs = {
                "type": ent_type,
                "offset": start,
                "length": end - start
            }
            for field in ("url", "user", "language"):
                val = getattr(ent, field, None) if hasattr(ent, field) else (ent.get(field) if isinstance(ent, dict) else None)
                if val is not None:
                    kwargs[field] = val
            new_entities.append(MessageEntity(**kwargs))
        except Exception as e:
            logger.warning("Entity restore warning: %s", e)

    if forced_style and forced_style != "none" and converted_text.strip():
        new_entities.append(MessageEntity(
            type=forced_style,
            offset=0,
            length=utf16_len(converted_text)
        ))

    new_entities.sort(key=lambda x: (x.offset, -x.length))
    return converted_text, new_entities


def convert_user_message_exact(message, forced_style=None, reroll=False):
    input_text = message.text or message.caption or ""
    original_entities = message.entities or message.caption_entities or []
    return convert_raw_text_and_entities(input_text, original_entities, forced_style=forced_style, reroll=reroll)


def reroll_existing_entities(text, serialized_entities, reset_exact=False):
    updated = []
    emoji_matches = emoji.emoji_list(text)

    u16_to_emoji = {}
    for m in emoji_matches:
        off = utf16_len(text[:m["match_start"]])
        u16_to_emoji[off] = text[m["match_start"]:m["match_end"]]

    for ent in serialized_entities:
        ent_copy = dict(ent)
        if ent_copy.get("type") == "custom_emoji":
            raw_emj = u16_to_emoji.get(ent_copy.get("offset"), "⭐")
            ent_copy["custom_emoji_id"] = str(
                resolve_exact_premium_id(raw_emj, reroll=not reset_exact)
            )
        updated.append(ent_copy)
    return updated


def serialize_entities(entities):
    res = []
    for e in (entities or []):
        d = e.to_dict() if hasattr(e, "to_dict") else dict(e)
        clean = {k: v for k, v in d.items() if v is not None}
        if clean.get("type") == "custom_emoji" and "custom_emoji_id" in clean:
            clean["custom_emoji_id"] = str(clean["custom_emoji_id"])
        res.append(clean)
    return res


# ============================================================
# ACCESS GUARD: BAN CHECK, MAINTENANCE MODE & FORCE JOIN
# ============================================================

def is_joined(user_id):
    if user_id == ADMIN_ID:
        return True

    channels = get_force_join_channels()
    if not channels:
        return True

    for channel in channels:
        try:
            member = bot.get_chat_member(channel, user_id)
            if member.status not in ("member", "administrator", "creator"):
                return False
            if getattr(member, "is_member", True) is False:
                return False
        except Exception as e:
            logger.warning("Force join check failed for %s: %s", channel, e)
            return False
    return True


def check_access_or_send(chat_id, user_id):
    if is_user_banned(user_id):
        send_pro_message(
            chat_id,
            "🚫 ACCESS SUSPENDED — BLACK MATRIX TRIBUNAL\n\n"
            "Your account has been restricted from using BMT Premium Emoji Studio.",
            bold_lines=["🚫 ACCESS SUSPENDED — BLACK MATRIX TRIBUNAL"]
        )
        return False

    if is_maintenance_active() and user_id != ADMIN_ID:
        reason = studio_settings.get("maintenance_reason", "Scheduled maintenance in progress.")
        send_pro_message(
            chat_id,
            "⚙️ STUDIO MAINTENANCE MODE ACTIVE\n\n"
            f"{reason}\n\n"
            "⏳ Please try again shortly!",
            bold_lines=["⚙️ STUDIO MAINTENANCE MODE ACTIVE"],
            quote_blocks=[reason]
        )
        return False

    if is_joined(user_id):
        register_user(user_id)
        return True

    quote_txt = (
        "Join our official Telegram channel(s) below to unlock full access to "
        "BMT Premium Emoji Studio, Inline Mode, Emoji Vault, and Pro Post Builder."
    )
    text = (
        "🔒 SECURITY GATE — BLACK MATRIX TRIBUNAL\n\n"
        f"{quote_txt}\n\n"
        "✨ Tap VERIFY & UNLOCK STUDIO after joining!"
    )

    send_pro_message(
        chat_id,
        text,
        bold_lines=["🔒 SECURITY GATE — BLACK MATRIX TRIBUNAL"],
        quote_blocks=[quote_txt],
        reply_markup=force_join_markup()
    )
    return False


def check_join_or_send(message):
    return check_access_or_send(message.chat.id, message.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data == "check_join")
def check_join_callback(call):
    if is_user_banned(call.from_user.id):
        bot.answer_callback_query(call.id, "🚫 Your account is banned.", show_alert=True)
        return
    if is_joined(call.from_user.id):
        register_user(call.from_user.id)
        bot.answer_callback_query(call.id, "✅ Verification Successful!")
        render_home_dashboard(call.message.chat.id, call.from_user.id)
    else:
        bot.answer_callback_query(
            call.id,
            "❌ Please join all required channels first!",
            show_alert=True
        )


# ============================================================
# WELCOME VIDEO LINK PARSER & HOME DASHBOARD
# ============================================================

def parse_telegram_channel_post_link(link):
    """
    Parses links like:
      https://t.me/channel_username/123
      https://t.me/c/1234567890/123
    Returns (from_chat_id, message_id) or (None, None).
    """
    if not link:
        return None, None
    link = link.strip()

    m_private = re.match(r"^https?://(?:t\.me|telegram\.me)/c/(\d+)/(\d+)$", link, re.I)
    if m_private:
        return int(f"-100{m_private.group(1)}"), int(m_private.group(2))

    m_public = re.match(r"^https?://(?:t\.me|telegram\.me)/([A-Za-z0-9_]{4,})/(\d+)$", link, re.I)
    if m_public:
        return f"@{m_public.group(1)}", int(m_public.group(2))

    return None, None


def get_welcome_payload(user_id):
    bot_user = get_bot_username()
    quote_block = (
        "✨ Welcome to the next-generation Telegram Premium Emoji Studio! "
        "Convert normal emojis 1:1 into animated premium emojis, mix [ID] tags "
        "with text, browse the Emoji Vault, or type @" + bot_user + " in ANY chat!"
    )
    text = (
        "👑 BLACK MATRIX TRIBUNAL — EMOJI STUDIO 👑\n\n"
        f"{quote_block}\n\n"
        "⚡ Normal ➜ Premium + Live Reroll\n"
        "🆔 Inline [ID] + Text Renderer\n"
        "✍️ Pro Text Formatter (Bold, Quote, Spoiler)\n"
        "📝 Pro Post Creator (Buttons + Media)\n"
        "💎 Curated Emoji Vault & Extra Tools\n\n"
        f"💻 Developer: {DEVELOPER}"
    )
    bold_lines = ["👑 BLACK MATRIX TRIBUNAL — EMOJI STUDIO 👑"]
    return text, bold_lines, [quote_block], bottom_reply_keyboard(user_id)


def render_home_dashboard(chat_id, user_id, message_id=None, send_bottom_kb=False):
    bot.clear_step_handler_by_chat_id(chat_id)
    text, bold_lines, quote_blocks, reply_kb = get_welcome_payload(user_id)

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=bold_lines,
            quote_blocks=quote_blocks
        )
        send_pro_message(
            chat_id,
            "🏠 Main menu active on bottom keyboard.",
            reply_markup=reply_kb
        )
        return

    welcome_link = (studio_settings.get("welcome_video_link") or "").strip()
    if welcome_link:
        src_chat, src_msg_id = parse_telegram_channel_post_link(welcome_link)
        if src_chat and src_msg_id:
            try:
                bot.copy_message(
                    chat_id=chat_id,
                    from_chat_id=src_chat,
                    message_id=src_msg_id
                )
            except Exception as e:
                logger.warning("Welcome channel video copy failed (%s): %s", welcome_link, e)

    send_pro_message(
        chat_id,
        text,
        bold_lines=bold_lines,
        quote_blocks=quote_blocks,
        reply_markup=reply_kb
    )


@bot.message_handler(commands=["start", "menu", "help"])
def start_command(message):
    if not check_join_or_send(message):
        return
    render_home_dashboard(message.chat.id, message.from_user.id)


@bot.message_handler(commands=["cancel"])
def cancel_command(message):
    if not check_join_or_send(message):
        return
    render_home_dashboard(message.chat.id, message.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data == "go_home")
def go_home_callback(call):
    bot.answer_callback_query(call.id, "🏠 Main Dashboard")
    render_home_dashboard(call.message.chat.id, call.from_user.id, call.message.message_id)


# ============================================================
# INLINE MODE: @botusername IN ANY PERSONAL / GROUP CHAT
# ============================================================

@bot.inline_handler(func=lambda query: True)
def inline_premium_emoji_handler(inline_query):
    user_id = inline_query.from_user.id
    if is_user_banned(user_id) or (is_maintenance_active() and user_id != ADMIN_ID):
        return

    raw_q = (inline_query.query or "").strip()
    if not raw_q:
        sample_text = "🔥 Welcome to BMT Premium Emoji Studio! 👑🚀"
        conv_sample, ents_sample = convert_raw_text_and_entities(sample_text)
        res = types.InlineQueryResultArticle(
            id="bmt_help_1",
            title="✨ Type any text + emojis or [emoji_id]...",
            description="Example: 🔥 Hello World 🚀 or [6084783054184778059]Hello",
            input_message_content=types.InputTextMessageContent(
                message_text=conv_sample,
                entities=ents_sample or None
            )
        )
        bot.answer_inline_query(inline_query.id, [res], cache_time=2)
        return

    results = []

    exact_text, exact_ents = convert_raw_text_and_entities(raw_q, reroll=False)
    if exact_text.strip():
        results.append(types.InlineQueryResultArticle(
            id="bmt_exact_" + str(random.randint(1000, 9999)),
            title="⚡ Exact 1:1 Premium Emoji",
            description=exact_text[:80],
            input_message_content=types.InputTextMessageContent(
                message_text=exact_text,
                entities=exact_ents or None
            )
        ))

    bold_text, bold_ents = convert_raw_text_and_entities(raw_q, forced_style="bold", reroll=False)
    if bold_text.strip():
        results.append(types.InlineQueryResultArticle(
            id="bmt_bold_" + str(random.randint(1000, 9999)),
            title="💪 Bold + Premium Emoji",
            description=bold_text[:80],
            input_message_content=types.InputTextMessageContent(
                message_text=bold_text,
                entities=bold_ents or None
            )
        ))

    quote_text, quote_ents = convert_raw_text_and_entities(raw_q, forced_style="blockquote", reroll=False)
    if quote_text.strip():
        results.append(types.InlineQueryResultArticle(
            id="bmt_quote_" + str(random.randint(1000, 9999)),
            title="📝 Quote Block + Premium Emoji",
            description=quote_text[:80],
            input_message_content=types.InputTextMessageContent(
                message_text=quote_text,
                entities=quote_ents or None
            )
        ))

    reroll_text, reroll_ents = convert_raw_text_and_entities(raw_q, reroll=True)
    if reroll_text.strip():
        results.append(types.InlineQueryResultArticle(
            id="bmt_reroll_" + str(random.randint(1000, 9999)),
            title="🎲 Shuffled Premium Variant",
            description=reroll_text[:80],
            input_message_content=types.InputTextMessageContent(
                message_text=reroll_text,
                entities=reroll_ents or None
            )
        ))

    try:
        bot.answer_inline_query(inline_query.id, results, cache_time=1)
    except Exception as e:
        logger.warning("Inline query answer error: %s", e)


# ============================================================
# MODULE 1: NORMAL TO PREMIUM EMOJI + LIVE REROLL
# ============================================================

def start_normal_to_premium_flow(chat_id, message_id=None):
    bot.clear_step_handler_by_chat_id(chat_id)
    quote_txt = (
        "Send any text or standard emojis (e.g. 🔥 🚀 👑 ❤️ 😂 ✅). "
        "Each emoji will transform into its exact matching animated premium emoji — "
        "and you can tap REROLL EMOJIS anytime to try different variations!"
    )
    text = (
        "⚡ NORMAL TO PREMIUM CONVERTER\n\n"
        f"{quote_txt}\n\n"
        "✍️ Type and send your message now:"
    )

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["⚡ NORMAL TO PREMIUM CONVERTER"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard()
        )
        dummy = types.Message(message_id, None, None, types.Chat(chat_id, "private"), "text", {}, "")
        bot.register_next_step_handler(dummy, handle_normal_to_premium_input)
    else:
        sent = send_pro_message(
            chat_id,
            text,
            bold_lines=["⚡ NORMAL TO PREMIUM CONVERTER"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_normal_to_premium_input)


@bot.message_handler(func=lambda m: m.text == BTN_NORMAL_TO_PREM)
def btn_normal_to_prem_handler(message):
    if not check_join_or_send(message):
        return
    start_normal_to_premium_flow(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_normal2prem")
def open_normal_to_premium(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "⚡ Normal to Premium Opened")
    start_normal_to_premium_flow(call.message.chat.id, call.message.message_id)


def build_conv_reroll_keyboard(conv_id):
    return {
        "inline_keyboard": [
            [
                {
                    "text": "REROLL EMOJIS",
                    "callback_data": f"convreroll_{conv_id}_shuffle",
                    "style": "primary",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["🎲"]
                },
                {
                    "text": "EXACT 1:1 RESET",
                    "callback_data": f"convreroll_{conv_id}_exact",
                    "style": "success",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["♻️"]
                }
            ],
            [
                {
                    "text": "CONVERT NEW TEXT",
                    "callback_data": "open_normal2prem",
                    "style": "primary",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["⚡"]
                },
                {
                    "text": "MAIN DASHBOARD",
                    "callback_data": "go_home",
                    "style": "danger",
                    "icon_custom_emoji_id": EXACT_EMOJI_MAP["🏠"]
                }
            ]
        ]
    }


def handle_normal_to_premium_input(message):
    if not check_join_or_send(message):
        return

    if message.text in ALL_BOTTOM_BUTTONS:
        route_bottom_button(message)
        return

    if message.text and message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    if message.content_type not in ("text", "photo"):
        sent = send_pro_message(
            message.chat.id,
            "❌ Please send text or a photo with caption:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_normal_to_premium_input)
        return

    converted_text, entities = convert_user_message_exact(message, reroll=False)
    if not converted_text.strip():
        sent = send_pro_message(
            message.chat.id,
            "❌ Empty text! Send any text with emojis:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_normal_to_premium_input)
        return

    conv_id = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
    ser_ents = serialize_entities(entities)
    conv_cache[conv_id] = {
        "owner_id": message.from_user.id,
        "text": converted_text,
        "entities": ser_ents,
        "photo_id": message.photo[-1].file_id if message.content_type == "photo" else None
    }

    reroll_kb = build_conv_reroll_keyboard(conv_id)

    if message.content_type == "photo":
        payload = {
            "chat_id": message.chat.id,
            "photo": conv_cache[conv_id]["photo_id"],
            "caption": converted_text,
            "reply_markup": reroll_kb
        }
        if ser_ents:
            payload["caption_entities"] = ser_ents
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto", json=payload, timeout=15)
    else:
        payload = {
            "chat_id": message.chat.id,
            "text": converted_text,
            "reply_markup": reroll_kb
        }
        if ser_ents:
            payload["entities"] = ser_ents
        resp = requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json=payload, timeout=15).json()
        if not resp.get("ok"):
            bot.send_message(message.chat.id, converted_text, entities=entities or None)


@bot.callback_query_handler(func=lambda call: call.data.startswith("convreroll_"))
def handle_conv_reroll_callback(call):
    parts = call.data.split("_", 2)
    if len(parts) != 3:
        return
    conv_id, mode = parts[1], parts[2]
    item = conv_cache.get(conv_id)

    if not item or item.get("owner_id") != call.from_user.id:
        bot.answer_callback_query(call.id, "❌ Session expired! Convert new text.", show_alert=True)
        return

    reset_exact = (mode == "exact")
    new_ents = reroll_existing_entities(item["text"], item["entities"], reset_exact=reset_exact)
    item["entities"] = new_ents

    reroll_kb = build_conv_reroll_keyboard(conv_id)

    if item.get("photo_id"):
        payload = {
            "chat_id": call.message.chat.id,
            "message_id": call.message.message_id,
            "caption": item["text"],
            "caption_entities": new_ents,
            "reply_markup": reroll_kb
        }
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageCaption", json=payload, timeout=15)
    else:
        payload = {
            "chat_id": call.message.chat.id,
            "message_id": call.message.message_id,
            "text": item["text"],
            "entities": new_ents,
            "reply_markup": reroll_kb
        }
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageText", json=payload, timeout=15)

    bot.answer_callback_query(
        call.id,
        "♻️ Reset to Exact 1:1 Emojis!" if reset_exact else "🎲 Rerolled New Premium Emojis!"
    )


# ============================================================
# MODULE 2: ID TO PREMIUM EMOJI RENDERER ([ID] + TEXT SUPPORT)
# ============================================================

def start_id_to_premium_flow(chat_id, message_id=None):
    bot.clear_step_handler_by_chat_id(chat_id)
    quote_txt = (
        "1️⃣ Inline [ID] + Text Mode:\n"
        "   [6084783054184778059]heello [6082360830068788555]\n"
        "2️⃣ Raw Emoji ID List Mode:\n"
        "   6336910583786383660 6336674562448563935"
    )
    text = (
        "🆔 ID TO PREMIUM EMOJI RENDERER\n\n"
        f"{quote_txt}\n\n"
        "💎 Send your [ID] + text or raw Emoji IDs now:"
    )

    test_rows = [[
        {
            "text": "TEST INLINE [ID] SAMPLE",
            "callback_data": "id2prem_sample",
            "style": "success",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["✨"]
        }
    ]]

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["🆔 ID TO PREMIUM EMOJI RENDERER"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(test_rows)
        )
        dummy = types.Message(message_id, None, None, types.Chat(chat_id, "private"), "text", {}, "")
        bot.register_next_step_handler(dummy, handle_id_to_premium_input)
    else:
        sent = send_pro_message(
            chat_id,
            text,
            bold_lines=["🆔 ID TO PREMIUM EMOJI RENDERER"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(test_rows)
        )
        bot.register_next_step_handler(sent, handle_id_to_premium_input)


@bot.message_handler(func=lambda m: m.text == BTN_ID_TO_PREM)
def btn_id_to_prem_handler(message):
    if not check_join_or_send(message):
        return
    start_id_to_premium_flow(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_id2prem")
def open_id_to_premium(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "🆔 ID to Premium Opened")
    start_id_to_premium_flow(call.message.chat.id, call.message.message_id)


@bot.callback_query_handler(func=lambda call: call.data == "id2prem_sample")
def send_id2prem_sample_cb(call):
    bot.answer_callback_query(call.id, "✨ Sample Rendered!")
    sample_raw = "[6084783054184778059]heello [6082360830068788555]"
    rendered_text, ents = parse_bracket_id_text(sample_raw)
    again_markup = back_to_home_keyboard([[
        {
            "text": "RENDER YOUR OWN [ID] TEXT",
            "callback_data": "open_id2prem",
            "style": "primary",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["🆔"]
        }
    ]])
    payload = {
        "chat_id": call.message.chat.id,
        "text": rendered_text,
        "entities": serialize_entities(ents),
        "reply_markup": again_markup
    }
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json=payload, timeout=15)


def handle_id_to_premium_input(message):
    if not check_join_or_send(message):
        return

    if message.text in ALL_BOTTOM_BUTTONS:
        route_bottom_button(message)
        return

    if message.text and message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    if not message.text:
        sent = send_pro_message(
            message.chat.id,
            "❌ Please send [emoji_id] text or numeric Custom Emoji IDs:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_id_to_premium_input)
        return

    again_markup = back_to_home_keyboard([[
        {
            "text": "RENDER MORE IDS",
            "callback_data": "open_id2prem",
            "style": "success",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["🆔"]
        }
    ]])

    if BRACKET_ID_PATTERN.search(message.text):
        rendered_text, entities = convert_raw_text_and_entities(message.text)
        payload = {
            "chat_id": message.chat.id,
            "text": rendered_text,
            "entities": serialize_entities(entities),
            "reply_markup": again_markup
        }
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json=payload, timeout=15)
        return

    raw_ids = re.findall(r"\b\d{15,22}\b", message.text)
    if not raw_ids:
        sent = send_pro_message(
            message.chat.id,
            "❌ No valid Emoji ID found! Use [6084783054184778059]hello or 17-20 digit IDs:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_id_to_premium_input)
        return

    raw_ids = raw_ids[:25]
    custom_entities = [
        MessageEntity(type="bold", offset=0, length=utf16_len("✨ RENDERED PREMIUM EMOJIS ✨")),
        MessageEntity(
            type="custom_emoji",
            offset=0,
            length=utf16_len("✨"),
            custom_emoji_id=EXACT_EMOJI_MAP["✨"]
        ),
        MessageEntity(
            type="custom_emoji",
            offset=utf16_len("✨ RENDERED PREMIUM EMOJIS "),
            length=utf16_len("✨"),
            custom_emoji_id=EXACT_EMOJI_MAP["✨"]
        )
    ]

    current_text = "✨ RENDERED PREMIUM EMOJIS ✨\n\n"
    for idx, eid in enumerate(raw_ids, start=1):
        prefix = f"{idx}. ⭐  ➜  "
        star_pos = utf16_len(current_text + f"{idx}. ")
        custom_entities.append(MessageEntity(
            type="custom_emoji",
            offset=star_pos,
            length=utf16_len("⭐"),
            custom_emoji_id=str(eid)
        ))
        code_start = utf16_len(current_text + prefix)
        custom_entities.append(MessageEntity(
            type="code",
            offset=code_start,
            length=utf16_len(eid)
        ))
        current_text += f"{prefix}{eid}\n"

    payload = {
        "chat_id": message.chat.id,
        "text": current_text.strip(),
        "entities": serialize_entities(custom_entities),
        "reply_markup": again_markup
    }
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json=payload, timeout=15)


# ============================================================
# MODULE 3: PRO TEXT FORMATTER
# ============================================================

TEXT_STYLE_OPTIONS = {
    "bold": ("BOLD TEXT", "💪"),
    "italic": ("ITALIC TEXT", "✨"),
    "underline": ("UNDERLINE", "📌"),
    "strikethrough": ("STRIKETHROUGH", "🚫"),
    "blockquote": ("QUOTE BLOCK", "📝"),
    "spoiler": ("SPOILER HIDDEN", "🔮"),
    "code": ("MONOSPACE CODE", "💻"),
    "none": ("PLAIN + PREMIUM EMOJI", "⭐")
}


def start_text_formatter_flow(chat_id, message_id=None):
    bot.clear_step_handler_by_chat_id(chat_id)
    quote_txt = (
        "Choose a rich text style below. Your text will be formatted in that "
        "style AND all emojis or [ID] tags inside will upgrade to animated premium emojis!"
    )
    text = (
        "✍️ PRO TEXT & EMOJI FORMATTER\n\n"
        f"{quote_txt}\n\n"
        "🎨 Select your desired formatting style:"
    )

    style_rows = [
        [
            {
                "text": "BOLD",
                "callback_data": "fmtstyle_bold",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["💪"]
            },
            {
                "text": "ITALIC",
                "callback_data": "fmtstyle_italic",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✨"]
            }
        ],
        [
            {
                "text": "QUOTE BLOCK",
                "callback_data": "fmtstyle_blockquote",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📝"]
            },
            {
                "text": "SPOILER",
                "callback_data": "fmtstyle_spoiler",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🔮"]
            }
        ],
        [
            {
                "text": "UNDERLINE",
                "callback_data": "fmtstyle_underline",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📌"]
            },
            {
                "text": "STRIKETHROUGH",
                "callback_data": "fmtstyle_strikethrough",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
            }
        ],
        [
            {
                "text": "MONOSPACE CODE",
                "callback_data": "fmtstyle_code",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["💻"]
            }
        ]
    ]

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["✍️ PRO TEXT & EMOJI FORMATTER"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(style_rows)
        )
    else:
        send_pro_message(
            chat_id,
            text,
            bold_lines=["✍️ PRO TEXT & EMOJI FORMATTER"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(style_rows)
        )


@bot.message_handler(func=lambda m: m.text == BTN_TEXT_FORMATTER)
def btn_text_formatter_handler(message):
    if not check_join_or_send(message):
        return
    start_text_formatter_flow(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_formatter")
def open_text_formatter(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "✍️ Text Formatter Opened")
    start_text_formatter_flow(call.message.chat.id, call.message.message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("fmtstyle_"))
def select_formatter_style(call):
    style_key = call.data.split("_", 1)[1]
    label, icon = TEXT_STYLE_OPTIONS.get(style_key, ("FORMATTED", "✨"))

    bot.answer_callback_query(call.id, f"{icon} {label}")
    bot.clear_step_handler_by_chat_id(call.message.chat.id)

    text = (
        f"{icon} SELECTED STYLE: {label}\n\n"
        "✍️ Now type and send the text you want to format with premium emojis:"
    )
    edit_pro_message(
        call.message.chat.id,
        call.message.message_id,
        text,
        bold_lines=[f"{icon} SELECTED STYLE: {label}"],
        reply_markup=back_to_home_keyboard()
    )
    bot.register_next_step_handler(call.message, handle_formatted_text_input, style_key)


def handle_formatted_text_input(message, style_key):
    if not check_join_or_send(message):
        return

    if message.text in ALL_BOTTOM_BUTTONS:
        route_bottom_button(message)
        return

    if message.text and message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    if not message.text or not message.text.strip():
        sent = send_pro_message(
            message.chat.id,
            "❌ Please send text content to format:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_formatted_text_input, style_key)
        return

    converted_text, entities = convert_user_message_exact(message, forced_style=style_key)

    again_markup = back_to_home_keyboard([[
        {
            "text": "FORMAT NEW TEXT",
            "callback_data": "open_formatter",
            "style": "primary",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["✍️"]
        }
    ]])

    payload = {
        "chat_id": message.chat.id,
        "text": converted_text,
        "entities": serialize_entities(entities),
        "reply_markup": again_markup
    }
    resp = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json=payload,
        timeout=15
    ).json()

    if not resp.get("ok"):
        bot.send_message(message.chat.id, converted_text, entities=entities or None)
        send_pro_message(message.chat.id, "✅ Formatted!", reply_markup=again_markup)


# ============================================================
# MODULE 4: MAKE PRO POST (OPTIONAL BUTTONS, OPTIONAL MEDIA, REROLL)
# ============================================================

def generate_post_id():
    while True:
        pid = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
        if pid not in posts_db:
            return pid


def valid_url(url):
    return bool(re.match(r"^https?://[^\s]+$", url.strip(), re.I))


def start_make_post_flow(chat_id, message_id=None):
    bot.clear_step_handler_by_chat_id(chat_id)
    quote_txt = (
        "Send your post text (with standard emojis or [emoji_id] tags). "
        "Next, you can choose text styling, optionally add a button or cancel/skip it, "
        "and optionally attach a photo, video, or GIF!"
    )
    text = (
        "📝 PRO POST CREATOR — STEP 1/4\n\n"
        f"{quote_txt}\n\n"
        "📤 Send your post text (or photo/video with caption) now:"
    )

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["📝 PRO POST CREATOR — STEP 1/4"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard()
        )
        dummy = types.Message(message_id, None, None, types.Chat(chat_id, "private"), "text", {}, "")
        bot.register_next_step_handler(dummy, handle_post_step1)
    else:
        sent = send_pro_message(
            chat_id,
            text,
            bold_lines=["📝 PRO POST CREATOR — STEP 1/4"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_post_step1)


@bot.message_handler(func=lambda m: m.text == BTN_MAKE_POST)
def btn_make_post_handler(message):
    if not check_join_or_send(message):
        return
    start_make_post_flow(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_makepost")
def open_make_post(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "📝 Make Pro Post")
    start_make_post_flow(call.message.chat.id, call.message.message_id)


def handle_post_step1(message):
    if not check_join_or_send(message):
        return

    if message.text in ALL_BOTTOM_BUTTONS:
        route_bottom_button(message)
        return

    if message.text and message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    media_type = None
    media_id = None
    if message.content_type == "photo":
        media_type = "photo"
        media_id = message.photo[-1].file_id
    elif message.content_type == "video":
        media_type = "video"
        media_id = message.video.file_id
    elif message.content_type == "animation":
        media_type = "animation"
        media_id = message.animation.file_id
    elif message.content_type != "text":
        sent = send_pro_message(
            message.chat.id,
            "❌ Send text, photo, video, or GIF:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_post_step1)
        return

    converted_text, entities = convert_user_message_exact(message)
    if not converted_text.strip():
        sent = send_pro_message(
            message.chat.id,
            "❌ Post caption/text cannot be empty. Send again:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_post_step1)
        return

    post_id = generate_post_id()
    posts_db[post_id] = {
        "id": post_id,
        "owner_id": message.from_user.id,
        "content": converted_text,
        "entities": serialize_entities(entities),
        "media_type": media_type,
        "media_id": media_id,
        "btn_name": None,
        "btn_url": None,
        "btn_style": None
    }
    save_posts()

    style_rows = [
        [
            {
                "text": "KEEP ORIGINAL",
                "callback_data": f"postfmt_{post_id}_none",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✅"]
            },
            {
                "text": "ALL BOLD",
                "callback_data": f"postfmt_{post_id}_bold",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["💪"]
            }
        ],
        [
            {
                "text": "QUOTE BLOCK",
                "callback_data": f"postfmt_{post_id}_blockquote",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📝"]
            },
            {
                "text": "ALL ITALIC",
                "callback_data": f"postfmt_{post_id}_italic",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✨"]
            }
        ]
    ]

    send_pro_message(
        message.chat.id,
        "✍️ PRO POST CREATOR — STEP 2/4\n\n"
        "Select the overall text formatting style for your post:",
        bold_lines=["✍️ PRO POST CREATOR — STEP 2/4"],
        reply_markup=back_to_home_keyboard(style_rows)
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("postfmt_"))
def handle_post_step2_format(call):
    parts = call.data.split("_", 2)
    if len(parts) != 3:
        return
    post_id, fmt = parts[1], parts[2]
    data = posts_db.get(post_id)

    if not data or data.get("owner_id") != call.from_user.id:
        bot.answer_callback_query(call.id, "❌ Post session expired!", show_alert=True)
        return

    if fmt != "none" and data["content"].strip():
        ents = data.get("entities", [])
        ents.append({
            "type": fmt,
            "offset": 0,
            "length": utf16_len(data["content"])
        })
        data["entities"] = ents
        save_posts()

    bot.answer_callback_query(call.id, "✅ Text Style Applied")
    ask_post_button_choice(call.message.chat.id, call.message.message_id, post_id)


def ask_post_button_choice(chat_id, message_id, post_id):
    rows = [
        [
            {
                "text": "ADD URL BUTTON",
                "callback_data": f"postbtnopt_{post_id}_add",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["➕"]
            },
            {
                "text": "SKIP / CANCEL BUTTON",
                "callback_data": f"postbtnopt_{post_id}_skip",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
            }
        ]
    ]
    edit_pro_message(
        chat_id,
        message_id,
        "🔘 PRO POST CREATOR — STEP 3/4 (OPTIONAL BUTTON)\n\n"
        "Do you want to attach a colorful inline URL button to this post?",
        bold_lines=["🔘 PRO POST CREATOR — STEP 3/4 (OPTIONAL BUTTON)"],
        reply_markup=back_to_home_keyboard(rows)
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("postbtnopt_"))
def handle_post_button_choice(call):
    parts = call.data.split("_", 2)
    if len(parts) != 3:
        return
    post_id, choice = parts[1], parts[2]
    data = posts_db.get(post_id)

    if not data or data.get("owner_id") != call.from_user.id:
        bot.answer_callback_query(call.id, "❌ Post session expired!", show_alert=True)
        return

    if choice == "skip":
        data["btn_name"] = None
        data["btn_url"] = None
        data["btn_style"] = None
        save_posts()
        bot.answer_callback_query(call.id, "⏭ Button Skipped")
        ask_post_media_choice(call.message.chat.id, call.message.message_id, post_id)
        return

    bot.answer_callback_query(call.id, "🔘 Enter Button Text")
    cancel_row = [[
        {
            "text": "CANCEL BUTTON",
            "callback_data": f"postbtnopt_{post_id}_skip",
            "style": "danger",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
        }
    ]]
    edit_pro_message(
        call.message.chat.id,
        call.message.message_id,
        "🔘 ENTER BUTTON LABEL\n\n"
        "Send the text for your button (e.g. JOIN CHANNEL):",
        bold_lines=["🔘 ENTER BUTTON LABEL"],
        reply_markup=back_to_home_keyboard(cancel_row)
    )
    bot.register_next_step_handler(call.message, handle_post_step3_btn_name, post_id)


def handle_post_step3_btn_name(message, post_id):
    if not check_join_or_send(message):
        return

    data = posts_db.get(post_id)
    if not data:
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    if not message.text or message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    data["btn_name"] = message.text.strip()[:64]
    save_posts()

    cancel_row = [[
        {
            "text": "CANCEL BUTTON",
            "callback_data": f"postbtnopt_{post_id}_skip",
            "style": "danger",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
        }
    ]]
    sent = send_pro_message(
        message.chat.id,
        "🔗 ENTER BUTTON URL\n\n"
        "Send the destination link for your button (e.g. https://t.me/bmt_coder_team):",
        bold_lines=["🔗 ENTER BUTTON URL"],
        reply_markup=back_to_home_keyboard(cancel_row)
    )
    bot.register_next_step_handler(sent, handle_post_step4_btn_url, post_id)


def handle_post_step4_btn_url(message, post_id):
    if not check_join_or_send(message):
        return

    data = posts_db.get(post_id)
    if not data:
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    if not message.text or not valid_url(message.text):
        cancel_row = [[
            {
                "text": "CANCEL BUTTON",
                "callback_data": f"postbtnopt_{post_id}_skip",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
            }
        ]]
        sent = send_pro_message(
            message.chat.id,
            "❌ Invalid link! Enter a valid http:// or https:// URL:",
            reply_markup=back_to_home_keyboard(cancel_row)
        )
        bot.register_next_step_handler(sent, handle_post_step4_btn_url, post_id)
        return

    data["btn_url"] = message.text.strip()
    save_posts()

    color_rows = [
        [
            {
                "text": "BLUE BUTTON",
                "callback_data": f"postclr_{post_id}_primary",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚀"]
            },
            {
                "text": "GREEN BUTTON",
                "callback_data": f"postclr_{post_id}_success",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✅"]
            }
        ],
        [
            {
                "text": "RED BUTTON",
                "callback_data": f"postclr_{post_id}_danger",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🔥"]
            },
            {
                "text": "DEFAULT STYLE",
                "callback_data": f"postclr_{post_id}_default",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["💎"]
            }
        ]
    ]

    send_pro_message(
        message.chat.id,
        "🎨 CHOOSE BUTTON COLOR THEME\n\n"
        "Pick the color style for your post's inline button:",
        bold_lines=["🎨 CHOOSE BUTTON COLOR THEME"],
        reply_markup=back_to_home_keyboard(color_rows)
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("postclr_"))
def handle_post_color_choice(call):
    parts = call.data.split("_", 2)
    if len(parts) != 3:
        return
    post_id, color_style = parts[1], parts[2]
    data = posts_db.get(post_id)

    if not data or data.get("owner_id") != call.from_user.id:
        bot.answer_callback_query(call.id, "❌ Post not found!", show_alert=True)
        return

    data["btn_style"] = None if color_style == "default" else color_style
    save_posts()

    bot.answer_callback_query(call.id, "✅ Button Color Saved")
    ask_post_media_choice(call.message.chat.id, call.message.message_id, post_id)


def ask_post_media_choice(chat_id, message_id, post_id):
    data = posts_db.get(post_id)
    if data and data.get("media_id"):
        publish_final_pro_post(chat_id, message_id, post_id)
        return

    rows = [
        [
            {
                "text": "ADD PHOTO / VIDEO / GIF",
                "callback_data": f"postmed_{post_id}_add",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📸"]
            },
            {
                "text": "PUBLISH TEXT ONLY",
                "callback_data": f"postmed_{post_id}_skip",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚀"]
            }
        ]
    ]
    edit_pro_message(
        chat_id,
        message_id,
        "📸 PRO POST CREATOR — STEP 4/4 (OPTIONAL MEDIA)\n\n"
        "Want to attach a Photo, Video, or GIF above your post text, or publish now?",
        bold_lines=["📸 PRO POST CREATOR — STEP 4/4 (OPTIONAL MEDIA)"],
        reply_markup=back_to_home_keyboard(rows)
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("postmed_"))
def handle_post_media_choice(call):
    parts = call.data.split("_", 2)
    if len(parts) != 3:
        return
    post_id, choice = parts[1], parts[2]
    data = posts_db.get(post_id)

    if not data or data.get("owner_id") != call.from_user.id:
        bot.answer_callback_query(call.id, "❌ Post not found!", show_alert=True)
        return

    if choice == "skip":
        bot.answer_callback_query(call.id, "🚀 Publishing Post!")
        publish_final_pro_post(call.message.chat.id, call.message.message_id, post_id)
        return

    bot.answer_callback_query(call.id, "📸 Send Photo, Video, or GIF")
    skip_row = [[
        {
            "text": "SKIP MEDIA & PUBLISH",
            "callback_data": f"postmed_{post_id}_skip",
            "style": "danger",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
        }
    ]]
    edit_pro_message(
        call.message.chat.id,
        call.message.message_id,
        "📸 SEND YOUR MEDIA\n\n"
        "Send a Photo, Video, or GIF now (your formatted text will become its caption):",
        bold_lines=["📸 SEND YOUR MEDIA"],
        reply_markup=back_to_home_keyboard(skip_row)
    )
    bot.register_next_step_handler(call.message, handle_post_media_upload, post_id)


def handle_post_media_upload(message, post_id):
    if not check_join_or_send(message):
        return

    data = posts_db.get(post_id)
    if not data:
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    if message.content_type == "photo":
        data["media_type"] = "photo"
        data["media_id"] = message.photo[-1].file_id
    elif message.content_type == "video":
        data["media_type"] = "video"
        data["media_id"] = message.video.file_id
    elif message.content_type == "animation":
        data["media_type"] = "animation"
        data["media_id"] = message.animation.file_id
    else:
        skip_row = [[
            {
                "text": "SKIP MEDIA & PUBLISH",
                "callback_data": f"postmed_{post_id}_skip",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🚫"]
            }
        ]]
        sent = send_pro_message(
            message.chat.id,
            "❌ Please send a valid Photo, Video, or GIF (or tap Skip Media):",
            reply_markup=back_to_home_keyboard(skip_row)
        )
        bot.register_next_step_handler(sent, handle_post_media_upload, post_id)
        return

    save_posts()
    publish_final_pro_post(message.chat.id, None, post_id)


def build_post_markup(data, include_reroll_controls=True):
    rows = []

    if data.get("btn_name") and data.get("btn_url"):
        btn_obj = {
            "text": data["btn_name"],
            "url": data["btn_url"],
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["⭐"]
        }
        if data.get("btn_style"):
            btn_obj["style"] = data["btn_style"]
        rows.append([btn_obj])

    if include_reroll_controls:
        post_id = data["id"]
        rows.append([
            {
                "text": "REROLL EMOJIS",
                "callback_data": f"postreroll_{post_id}_shuffle",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🎲"]
            },
            {
                "text": "EXACT RESET",
                "callback_data": f"postreroll_{post_id}_exact",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["♻️"]
            }
        ])
        rows.append([
            {
                "text": "LOCK FINAL POST (REMOVE REROLL BAR)",
                "callback_data": f"postreroll_{post_id}_lock",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🔒"]
            }
        ])

    return {"inline_keyboard": rows} if rows else None


def publish_final_pro_post(chat_id, prompt_msg_id, post_id):
    data = posts_db.get(post_id)
    if not data:
        return

    if prompt_msg_id:
        try:
            bot.delete_message(chat_id, prompt_msg_id)
        except Exception:
            pass

    markup_dict = build_post_markup(data, include_reroll_controls=True)
    clean_entities = data.get("entities", [])
    m_type = data.get("media_type")
    m_id = data.get("media_id")

    if m_type == "photo" and m_id:
        payload = {
            "chat_id": chat_id,
            "photo": m_id,
            "caption": data["content"],
            "reply_markup": markup_dict
        }
        if clean_entities:
            payload["caption_entities"] = clean_entities
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto", json=payload, timeout=15)
    elif m_type == "video" and m_id:
        payload = {
            "chat_id": chat_id,
            "video": m_id,
            "caption": data["content"],
            "reply_markup": markup_dict
        }
        if clean_entities:
            payload["caption_entities"] = clean_entities
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendVideo", json=payload, timeout=15)
    elif m_type == "animation" and m_id:
        payload = {
            "chat_id": chat_id,
            "animation": m_id,
            "caption": data["content"],
            "reply_markup": markup_dict
        }
        if clean_entities:
            payload["caption_entities"] = clean_entities
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendAnimation", json=payload, timeout=15)
    else:
        payload = {
            "chat_id": chat_id,
            "text": data["content"],
            "reply_markup": markup_dict
        }
        if clean_entities:
            payload["entities"] = clean_entities
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json=payload, timeout=15)

    send_pro_message(
        chat_id,
        f"✅ PRO POST READY! (ID: {post_id})\n"
        "🎲 Tap REROLL EMOJIS on your post above to test other animated styles!\n"
        "🔒 Tap LOCK FINAL POST to remove the reroll bar before forwarding:",
        code_words=[post_id],
        reply_markup=back_to_home_keyboard([[
            {
                "text": "CREATE ANOTHER POST",
                "callback_data": "open_makepost",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📝"]
            }
        ]])
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("postreroll_"))
def handle_post_reroll_callback(call):
    parts = call.data.split("_", 2)
    if len(parts) != 3:
        return
    post_id, action = parts[1], parts[2]
    data = posts_db.get(post_id)

    if not data or data.get("owner_id") != call.from_user.id:
        bot.answer_callback_query(call.id, "❌ Post not found!", show_alert=True)
        return

    if action == "lock":
        final_markup = build_post_markup(data, include_reroll_controls=False)
        req_body = {
            "chat_id": call.message.chat.id,
            "message_id": call.message.message_id
        }
        if final_markup:
            req_body["reply_markup"] = final_markup
        else:
            req_body["reply_markup"] = {"inline_keyboard": []}
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageReplyMarkup",
            json=req_body,
            timeout=15
        )
        bot.answer_callback_query(call.id, "🔒 Post Locked & Ready to Forward!")
        return

    reset_exact = (action == "exact")
    new_ents = reroll_existing_entities(data["content"], data.get("entities", []), reset_exact=reset_exact)
    data["entities"] = new_ents
    save_posts()

    markup_dict = build_post_markup(data, include_reroll_controls=True)

    if data.get("media_type") in ("photo", "video", "animation"):
        payload = {
            "chat_id": call.message.chat.id,
            "message_id": call.message.message_id,
            "caption": data["content"],
            "caption_entities": new_ents,
            "reply_markup": markup_dict
        }
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageCaption", json=payload, timeout=15)
    else:
        payload = {
            "chat_id": call.message.chat.id,
            "message_id": call.message.message_id,
            "text": data["content"],
            "entities": new_ents,
            "reply_markup": markup_dict
        }
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageText", json=payload, timeout=15)

    bot.answer_callback_query(
        call.id,
        "♻️ Reset to Exact 1:1 Emojis!" if reset_exact else "🎲 Rerolled New Premium Emojis!"
    )


# ============================================================
# MODULE 5: EMOJI VAULT (CURATED PREMIUM PACKS + COPYABLE IDs)
# ============================================================

def start_emoji_vault_flow(chat_id, message_id=None):
    bot.clear_step_handler_by_chat_id(chat_id)
    quote_txt = (
        "Browse curated categories of animated Telegram Premium Emojis! "
        "Each pack shows the live animated emoji alongside its copyable ID "
        "so you can paste [ID] directly into your messages or posts."
    )
    text = (
        "💎 BMT PREMIUM EMOJI VAULT\n\n"
        f"{quote_txt}\n\n"
        "📂 Select a category below:"
    )

    cat_rows = [
        [
            {
                "text": "VIP & BADGES",
                "callback_data": "vault_badges",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["💎"]
            },
            {
                "text": "ANIMATED HEARTS",
                "callback_data": "vault_hearts",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["❤️"]
            }
        ],
        [
            {
                "text": "CYBER & GAMING",
                "callback_data": "vault_cyber",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["👾"]
            },
            {
                "text": "UI & CHANNEL",
                "callback_data": "vault_ui",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["📢"]
            }
        ],
        [
            {
                "text": "RANDOM 10 SURPRISE",
                "callback_data": "vault_random",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🎲"]
            }
        ]
    ]

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["💎 BMT PREMIUM EMOJI VAULT"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(cat_rows)
        )
    else:
        send_pro_message(
            chat_id,
            text,
            bold_lines=["💎 BMT PREMIUM EMOJI VAULT"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(cat_rows)
        )


@bot.message_handler(func=lambda m: m.text == BTN_EMOJI_VAULT)
def btn_emoji_vault_handler(message):
    if not check_join_or_send(message):
        return
    start_emoji_vault_flow(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_vault")
def open_emoji_vault_cb(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "💎 Emoji Vault")
    start_emoji_vault_flow(call.message.chat.id, call.message.message_id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("vault_"))
def handle_vault_category(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return

    cat_key = call.data.split("_", 1)[1]
    bot.answer_callback_query(call.id, "✨ Loading Emoji Pack...")

    if cat_key == "random":
        title = "🎲 RANDOM 10 PREMIUM EMOJIS"
        picked = random.sample(ALL_PREMIUM_IDS, min(10, len(ALL_PREMIUM_IDS)))
        items = [(f"Mystery #{i+1}", cid) for i, cid in enumerate(picked)]
    else:
        cat = EMOJI_VAULT_CATEGORIES.get(cat_key, EMOJI_VAULT_CATEGORIES["badges"])
        title = f"{cat['icon']} {cat['title']}"
        items = cat["items"]

    entities = [MessageEntity(type="bold", offset=0, length=utf16_len(title))]
    for m in emoji.emoji_list(title):
        raw_e = title[m["match_start"]:m["match_end"]]
        entities.append(MessageEntity(
            type="custom_emoji",
            offset=utf16_len(title[:m["match_start"]]),
            length=utf16_len(raw_e),
            custom_emoji_id=resolve_exact_premium_id(raw_e)
        ))

    text_out = f"{title}\n\n"
    for label, cid in items:
        line_prefix = f"⭐ {label}\n   ID: "
        star_offset = utf16_len(text_out)
        entities.append(MessageEntity(
            type="custom_emoji",
            offset=star_offset,
            length=utf16_len("⭐"),
            custom_emoji_id=str(cid)
        ))
        code_offset = utf16_len(text_out + line_prefix)
        entities.append(MessageEntity(
            type="code",
            offset=code_offset,
            length=utf16_len(f"[{cid}]")
        ))
        text_out += f"{line_prefix}[{cid}]\n\n"

    nav_rows = [[
        {
            "text": "BACK TO VAULT",
            "callback_data": "open_vault",
            "style": "primary",
            "icon_custom_emoji_id": EXACT_EMOJI_MAP["💎"]
        }
    ]]

    payload = {
        "chat_id": call.message.chat.id,
        "message_id": call.message.message_id,
        "text": text_out.strip(),
        "entities": serialize_entities(entities),
        "reply_markup": back_to_home_keyboard(nav_rows)
    }
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageText", json=payload, timeout=15)


# ============================================================
# MODULE 6: MORE PREMIUM TOOLS (EXTRACT IDs, PRESETS, SPACED TEXT, INLINE GUIDE)
# ============================================================

def start_more_premium_tools_flow(chat_id, message_id=None):
    bot.clear_step_handler_by_chat_id(chat_id)
    bot_user = get_bot_username()
    quote_txt = (
        f"Type @{bot_user} followed by any text or emojis in ANY personal chat "
        "or group to send animated premium emojis live — or use our pro creator tools below!"
    )
    text = (
        "✨ MORE PREMIUM STUDIO TOOLS\n\n"
        f"{quote_txt}\n\n"
        "🛠️ Choose an extra tool:"
    )

    rows = [
        [
            {
                "text": "EXTRACT EMOJI IDs",
                "callback_data": "moretool_extract",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🔍"]
            },
            {
                "text": "VIP POST PRESETS",
                "callback_data": "moretool_presets",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["👑"]
            }
        ],
        [
            {
                "text": "SPACED AESTHETIC TEXT",
                "callback_data": "moretool_spaced",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✨"]
            },
            {
                "text": "INLINE CHAT GUIDE",
                "callback_data": "moretool_inline",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["💬"] if "💬" in EXACT_EMOJI_MAP else EXACT_EMOJI_MAP["⚡"]
            }
        ]
    ]

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["✨ MORE PREMIUM STUDIO TOOLS"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(rows)
        )
    else:
        send_pro_message(
            chat_id,
            text,
            bold_lines=["✨ MORE PREMIUM STUDIO TOOLS"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard(rows)
        )


@bot.message_handler(func=lambda m: m.text == BTN_EXTRA_TOOLS)
def btn_extra_tools_handler(message):
    if not check_join_or_send(message):
        return
    start_more_premium_tools_flow(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_moretools")
def open_more_tools_cb(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "✨ More Tools")
    start_more_premium_tools_flow(call.message.chat.id, call.message.message_id)


@bot.callback_query_handler(func=lambda call: call.data == "moretool_extract")
def moretool_extract_cb(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "🔍 Emoji ID Extractor")
    bot.clear_step_handler_by_chat_id(call.message.chat.id)
    edit_pro_message(
        call.message.chat.id,
        call.message.message_id,
        "🔍 PREMIUM EMOJI ID EXTRACTOR\n\n"
        "Forward or send any message containing Telegram Premium Emojis, "
        "and I will extract every Custom Emoji ID for you!",
        bold_lines=["🔍 PREMIUM EMOJI ID EXTRACTOR"],
        reply_markup=back_to_home_keyboard()
    )
    bot.register_next_step_handler(call.message, handle_extract_emoji_ids)


def handle_extract_emoji_ids(message):
    if not check_join_or_send(message):
        return
    if message.text in ALL_BOTTOM_BUTTONS:
        route_bottom_button(message)
        return

    ents = (message.entities or []) + (message.caption_entities or [])
    text_src = message.text or message.caption or ""
    found = []

    for e in ents:
        if e.type == "custom_emoji" and getattr(e, "custom_emoji_id", None):
            found.append(str(e.custom_emoji_id))

    if not found and text_src:
        for m in emoji.emoji_list(text_src):
            raw_e = text_src[m["match_start"]:m["match_end"]]
            found.append(resolve_exact_premium_id(raw_e))

    if not found:
        sent = send_pro_message(
            message.chat.id,
            "❌ No premium or standard emojis detected in that message. Try again:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_extract_emoji_ids)
        return

    lines = ["🔍 EXTRACTED EMOJI IDs:\n"]
    code_list = []
    for idx, cid in enumerate(found[:25], 1):
        lines.append(f"{idx}. [{cid}]")
        code_list.append(f"[{cid}]")

    send_pro_message(
        message.chat.id,
        "\n".join(lines),
        bold_lines=["🔍 EXTRACTED EMOJI IDs:"],
        code_words=code_list,
        reply_markup=back_to_home_keyboard([[
            {
                "text": "EXTRACT MORE",
                "callback_data": "moretool_extract",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🔍"]
            }
        ]])
    )


@bot.callback_query_handler(func=lambda call: call.data == "moretool_presets")
def moretool_presets_cb(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "👑 Ready-Made VIP Presets")

    presets = [
        "👑 VIP ANNOUNCEMENT 👑\n🔥 New Update Live Now! 🚀\n✅ Join Official Channel Below 👇",
        "⚡ FLASH GIVEAWAY ALERT ⚡\n💎 10x Telegram Premium Drops 🎁\n🏆 Fast Claim Before Expired ⏳",
        "🛡️ BLACK MATRIX TRIBUNAL 🛡️\n💻 Cyber Security & Bot Studio 🤖\n✨ Powered By @Unkonwn_BMT 🚀"
    ]

    for p in presets:
        conv, ents = convert_raw_text_and_entities(p, forced_style="bold")
        payload = {
            "chat_id": call.message.chat.id,
            "text": conv,
            "entities": serialize_entities(ents)
        }
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json=payload, timeout=15)

    send_pro_message(
        call.message.chat.id,
        "✅ 3 Ready-Made VIP Post Presets generated above! Forward or edit any of them.",
        reply_markup=back_to_home_keyboard()
    )


@bot.callback_query_handler(func=lambda call: call.data == "moretool_spaced")
def moretool_spaced_cb(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "✨ Spaced Aesthetic Text")
    bot.clear_step_handler_by_chat_id(call.message.chat.id)
    edit_pro_message(
        call.message.chat.id,
        call.message.message_id,
        "✨ SPACED AESTHETIC TEXT GENERATOR\n\n"
        "Send any short title or text (e.g. 🔥 BLACK MATRIX 👑) and I will convert it into spaced luxury typography with premium emojis:",
        bold_lines=["✨ SPACED AESTHETIC TEXT GENERATOR"],
        reply_markup=back_to_home_keyboard()
    )
    bot.register_next_step_handler(call.message, handle_spaced_aesthetic_input)


def handle_spaced_aesthetic_input(message):
    if not check_join_or_send(message):
        return
    if message.text in ALL_BOTTOM_BUTTONS:
        route_bottom_button(message)
        return
    if not message.text or not message.text.strip():
        sent = send_pro_message(message.chat.id, "❌ Send text to stylize:", reply_markup=back_to_home_keyboard())
        bot.register_next_step_handler(sent, handle_spaced_aesthetic_input)
        return

    raw = message.text.strip()
    spaced_chars = []
    for ch in raw:
        if ch == " ":
            spaced_chars.append("   ")
        else:
            spaced_chars.append(ch + " ")
    spaced_str = "".join(spaced_chars).strip()
    conv, ents = convert_raw_text_and_entities(spaced_str, forced_style="bold")

    payload = {
        "chat_id": message.chat.id,
        "text": conv,
        "entities": serialize_entities(ents),
        "reply_markup": back_to_home_keyboard([[
            {
                "text": "MAKE ANOTHER SPACED TEXT",
                "callback_data": "moretool_spaced",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["✨"]
            }
        ]])
    }
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json=payload, timeout=15)


@bot.callback_query_handler(func=lambda call: call.data == "moretool_inline")
def moretool_inline_cb(call):
    bot.answer_callback_query(call.id, "💬 Inline Guide")
    bot_user = get_bot_username()
    quote_txt = (
        f"1. Open ANY personal chat or group.\n"
        f"2. Type @{bot_user} 🔥 Hello World 🚀\n"
        f"   or @{bot_user} [6084783054184778059]heello\n"
        "3. Tap the popup result to send animated premium emojis immediately!"
    )
    edit_pro_message(
        call.message.chat.id,
        call.message.message_id,
        "💬 INLINE PERSONAL CHAT MODE\n\n"
        f"{quote_txt}",
        bold_lines=["💬 INLINE PERSONAL CHAT MODE"],
        quote_blocks=[quote_txt],
        reply_markup=back_to_home_keyboard()
    )


# ============================================================
# MODULE 7: USER PROFILE & STATS
# ============================================================

def start_user_stats_flow(chat_id, user_id, message_id=None):
    my_posts = sum(1 for p in posts_db.values() if p.get("owner_id") == user_id)
    total_mapped = len(EXACT_EMOJI_MAP)
    pool_size = len(ALL_PREMIUM_IDS)
    bot_user = get_bot_username()

    quote_txt = (
        f"👤 User ID: {user_id}\n"
        f"📝 Posts Created: {my_posts}\n"
        f"💎 Mapped 1:1 Emojis: {total_mapped}+\n"
        f"🎲 Reroll Emoji Pool: {pool_size}+ Animated IDs\n"
        f"💬 Inline Mode: @{bot_user}\n"
        "👑 Membership Tier: VIP UNLOCKED"
    )
    text = (
        "📊 BMT CREATOR PROFILE & STATS\n\n"
        f"{quote_txt}\n\n"
        f"💻 Studio Developer: {DEVELOPER}"
    )

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["📊 BMT CREATOR PROFILE & STATS"],
            code_words=[str(user_id)],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard()
        )
    else:
        send_pro_message(
            chat_id,
            text,
            bold_lines=["📊 BMT CREATOR PROFILE & STATS"],
            code_words=[str(user_id)],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard()
        )


@bot.message_handler(func=lambda m: m.text == BTN_MY_PROFILE)
def btn_my_profile_handler(message):
    if not check_join_or_send(message):
        return
    start_user_stats_flow(message.chat.id, message.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_stats")
def open_user_stats(call):
    if not check_access_or_send(call.message.chat.id, call.from_user.id):
        return
    bot.answer_callback_query(call.id, "📊 Profile Loaded")
    start_user_stats_flow(call.message.chat.id, call.from_user.id, call.message.message_id)


# ============================================================
# MODULE 8: ADMIN CONTROL PANEL (FORCE JOIN, BAN/UNBAN, MAINTENANCE, WELCOME VIDEO)
# ============================================================

def start_admin_panel_flow(chat_id, message_id=None):
    bot.clear_step_handler_by_chat_id(chat_id)
    maint_status = "ACTIVE (LOCKED)" if is_maintenance_active() else "OFF (PUBLIC)"
    fsub_count = len(get_force_join_channels())
    banned_count = len(get_banned_users())
    w_vid = studio_settings.get("welcome_video_link") or "Not Set"

    quote_txt = (
        f"⚙️ Maintenance Mode: {maint_status}\n"
        f"🔐 Force Join Channels: {fsub_count}\n"
        f"🚫 Banned Users: {banned_count}\n"
        f"🎬 Welcome Video Link: {w_vid}"
    )
    text = (
        "🛠 BMT ADMINISTRATOR COMMAND CENTER\n\n"
        f"{quote_txt}\n\n"
        "⚡ Select an administrative module:"
    )

    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["🛠 BMT ADMINISTRATOR COMMAND CENTER"],
            quote_blocks=[quote_txt],
            reply_markup=admin_panel_keyboard()
        )
    else:
        send_pro_message(
            chat_id,
            text,
            bold_lines=["🛠 BMT ADMINISTRATOR COMMAND CENTER"],
            quote_blocks=[quote_txt],
            reply_markup=admin_panel_keyboard()
        )


@bot.message_handler(func=lambda m: m.text == BTN_ADMIN_PANEL)
def btn_admin_panel_handler(message):
    if message.from_user.id != ADMIN_ID:
        return
    start_admin_panel_flow(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data == "open_admin")
def open_admin_panel_cb(call):
    if call.from_user.id != ADMIN_ID:
        bot.answer_callback_query(call.id, "❌ Unauthorized!", show_alert=True)
        return
    bot.answer_callback_query(call.id, "🛠 Admin Command Center")
    start_admin_panel_flow(call.message.chat.id, call.message.message_id)


def render_fsub_manager(chat_id, message_id=None):
    channels = get_force_join_channels()
    ch_lines = "\n".join(f"• {ch}" for ch in channels) if channels else "• None configured (Open to all)"

    rows = [
        [
            {
                "text": "ADD CHANNEL",
                "callback_data": "admin_fsub_add",
                "style": "success",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["➕"]
            },
            {
                "text": "REMOVE CHANNEL",
                "callback_data": "admin_fsub_rem",
                "style": "danger",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["➖"]
            }
        ],
        [
            {
                "text": "BACK TO ADMIN PANEL",
                "callback_data": "open_admin",
                "style": "primary",
                "icon_custom_emoji_id": EXACT_EMOJI_MAP["🛠"]
            }
        ]
    ]

    text = (
        "🔐 FORCE JOIN CHANNEL MANAGER\n\n"
        f"Active Channels ({len(channels)}):\n{ch_lines}"
    )
    if message_id:
        edit_pro_message(
            chat_id,
            message_id,
            text,
            bold_lines=["🔐 FORCE JOIN CHANNEL MANAGER"],
            reply_markup={"inline_keyboard": rows}
        )
    else:
        send_pro_message(
            chat_id,
            text,
            bold_lines=["🔐 FORCE JOIN CHANNEL MANAGER"],
            reply_markup={"inline_keyboard": rows}
        )


@bot.callback_query_handler(func=lambda call: call.data.startswith("admin_"))
def handle_admin_actions(call):
    if call.from_user.id != ADMIN_ID:
        bot.answer_callback_query(call.id, "❌ Unauthorized!", show_alert=True)
        return

    action = call.data

    if action == "admin_status":
        bot.answer_callback_query(call.id, "📊 Telemetry Refreshed")
        quote_txt = (
            f"👥 Registered Users: {len(registered_users)}\n"
            f"🚫 Banned Users: {len(get_banned_users())}\n"
            f"📝 Total Saved Posts: {len(posts_db)}\n"
            f"💎 Mapped 1:1 Emojis: {len(EXACT_EMOJI_MAP)}\n"
            f"🎲 Reroll Pool IDs: {len(ALL_PREMIUM_IDS)}\n"
            f"🔐 Force Join Channels: {len(get_force_join_channels())}\n"
            "🚀 Engine Status: ONLINE & OPTIMAL"
        )
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            f"📊 BMT LIVE SYSTEM TELEMETRY\n\n{quote_txt}",
            bold_lines=["📊 BMT LIVE SYSTEM TELEMETRY"],
            quote_blocks=[quote_txt],
            reply_markup=admin_panel_keyboard()
        )

    elif action == "admin_toggle_maint":
        new_state = not is_maintenance_active()
        studio_settings["maintenance_mode"] = new_state
        save_settings()
        bot.answer_callback_query(
            call.id,
            "⚙️ Maintenance Mode ENABLED!" if new_state else "✅ Maintenance Mode DISABLED!"
        )
        start_admin_panel_flow(call.message.chat.id, call.message.message_id)

    elif action == "admin_fsub":
        bot.answer_callback_query(call.id, "🔐 Force Join Channels")
        render_fsub_manager(call.message.chat.id, call.message.message_id)

    elif action == "admin_fsub_add":
        bot.answer_callback_query(call.id, "➕ Add Force Join Channel")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            "➕ ADD FORCE JOIN CHANNEL\n\n"
            "Send the channel @username or public t.me link (make sure the bot is admin in that channel):",
            bold_lines=["➕ ADD FORCE JOIN CHANNEL"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, handle_admin_add_fsub)

    elif action == "admin_fsub_rem":
        bot.answer_callback_query(call.id, "➖ Remove Force Join Channel")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        channels = get_force_join_channels()
        ch_lines = "\n".join(f"• {ch}" for ch in channels) if channels else "• None"
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            "➖ REMOVE FORCE JOIN CHANNEL\n\n"
            f"Current Channels:\n{ch_lines}\n\n"
            "Send the @username to remove (or send ALL to clear all):",
            bold_lines=["➖ REMOVE FORCE JOIN CHANNEL"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, handle_admin_rem_fsub)

    elif action == "admin_welcome_vid":
        bot.answer_callback_query(call.id, "🎬 Welcome Video Link")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        curr = studio_settings.get("welcome_video_link") or "Not Set"
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            "🎬 WELCOME CHANNEL VIDEO LINK\n\n"
            f"Current Link: {curr}\n\n"
            "Send a Telegram channel post link containing your welcome video "
            "(e.g. https://t.me/bmt_coder_team/15) or send OFF to disable:",
            bold_lines=["🎬 WELCOME CHANNEL VIDEO LINK"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, handle_admin_welcome_video)

    elif action == "admin_ban_user":
        bot.answer_callback_query(call.id, "🚫 Ban User")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            "🚫 BAN USER FROM STUDIO\n\n"
            "Send the numeric Telegram User ID to ban:",
            bold_lines=["🚫 BAN USER FROM STUDIO"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, handle_admin_ban_user)

    elif action == "admin_unban_user":
        bot.answer_callback_query(call.id, "✅ Unban User")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            "✅ UNBAN USER\n\n"
            "Send the numeric Telegram User ID to unban:",
            bold_lines=["✅ UNBAN USER"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, handle_admin_unban_user)

    elif action == "admin_ban_list":
        bot.answer_callback_query(call.id, "🚫 Banned Users List")
        banned = sorted(get_banned_users())
        txt_list = "\n".join(f"• {u}" for u in banned[:40]) if banned else "• No banned users."
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            f"🚫 BANNED USERS ({len(banned)})\n\n{txt_list}",
            bold_lines=[f"🚫 BANNED USERS ({len(banned)})"],
            code_words=[str(u) for u in banned[:15]],
            reply_markup=admin_panel_keyboard()
        )

    elif action == "admin_user_lookup":
        bot.answer_callback_query(call.id, "🔍 User Lookup")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            "🔍 USER MANAGEMENT LOOKUP\n\n"
            "Send a numeric Telegram User ID to inspect their status, post count, and ban state:",
            bold_lines=["🔍 USER MANAGEMENT LOOKUP"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, handle_admin_user_lookup)

    elif action == "admin_broadcast":
        bot.answer_callback_query(call.id, "📢 Broadcast Mode")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            "📢 GLOBAL BROADCAST SYSTEM\n\n"
            "Send any text, photo, video, or media message to broadcast to all users:",
            bold_lines=["📢 GLOBAL BROADCAST SYSTEM"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, perform_broadcast)

    elif action == "admin_addemoji":
        bot.answer_callback_query(call.id, "➕ Add Emoji Mapping")
        bot.clear_step_handler_by_chat_id(call.message.chat.id)
        quote_txt = (
            "Send one or multiple lines in this format:\n"
            "✨ - 5211065583805673493\n"
            "🔥 - 6336910583786383660\n\n"
            "Sets 1:1 emoji match AND adds IDs to the Reroll Pool!"
        )
        edit_pro_message(
            call.message.chat.id,
            call.message.message_id,
            f"➕ ADD EMOJI MAPPINGS (MULTI-LINE)\n\n{quote_txt}",
            bold_lines=["➕ ADD EMOJI MAPPINGS (MULTI-LINE)"],
            quote_blocks=[quote_txt],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(call.message, handle_admin_add_emoji)

    elif action == "admin_export":
        bot.answer_callback_query(call.id, "📦 Exporting Database...")
        save_users()
        if os.path.exists(USERS_FILE):
            with open(USERS_FILE, "rb") as f:
                bot.send_document(
                    ADMIN_ID,
                    f,
                    caption=f"📦 BMT Users Backup ({len(registered_users)} users)"
                )


def handle_admin_add_fsub(message):
    if message.from_user.id != ADMIN_ID:
        return
    if not message.text or message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    raw = message.text.strip()
    if raw.startswith("https://t.me/") or raw.startswith("http://t.me/"):
        raw = "@" + raw.split("t.me/", 1)[1].strip("/").split("/")[0]
    elif not raw.startswith("@") and not raw.startswith("-100"):
        raw = "@" + raw

    channels = get_force_join_channels()
    if raw not in channels:
        channels.append(raw)
        studio_settings["force_join_channels"] = channels
        save_settings()

    send_pro_message(
        ADMIN_ID,
        f"✅ FORCE JOIN CHANNEL ADDED: {raw}\nMake sure the bot is an admin in {raw} so it can verify members.",
        bold_lines=[f"✅ FORCE JOIN CHANNEL ADDED: {raw}"],
        reply_markup=admin_panel_keyboard()
    )


def handle_admin_rem_fsub(message):
    if message.from_user.id != ADMIN_ID:
        return
    if not message.text or message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    raw = message.text.strip()
    if raw.upper() == "ALL":
        studio_settings["force_join_channels"] = []
        save_settings()
        send_pro_message(
            ADMIN_ID,
            "✅ All Force Join channels removed.",
            reply_markup=admin_panel_keyboard()
        )
        return

    if not raw.startswith("@") and not raw.startswith("-100"):
        raw = "@" + raw

    channels = get_force_join_channels()
    updated = [c for c in channels if c.lower() != raw.lower()]
    studio_settings["force_join_channels"] = updated
    save_settings()

    send_pro_message(
        ADMIN_ID,
        f"✅ Updated Force Join list (removed {raw} if present).",
        reply_markup=admin_panel_keyboard()
    )


def handle_admin_welcome_video(message):
    if message.from_user.id != ADMIN_ID:
        return
    if not message.text or message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    raw = message.text.strip()
    if raw.upper() == "OFF":
        studio_settings["welcome_video_link"] = ""
        save_settings()
        send_pro_message(
            ADMIN_ID,
            "✅ Welcome video disabled.",
            reply_markup=admin_panel_keyboard()
        )
        return

    src_chat, src_msg = parse_telegram_channel_post_link(raw)
    if not src_chat or not src_msg:
        sent = send_pro_message(
            ADMIN_ID,
            "❌ Invalid Telegram channel post link! Send a link like https://t.me/channelname/123 or OFF:",
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_admin_welcome_video)
        return

    studio_settings["welcome_video_link"] = raw
    save_settings()
    send_pro_message(
        ADMIN_ID,
        f"✅ WELCOME VIDEO LINK SAVED!\n🔗 {raw}\n\nMake sure the bot is a member/admin of that channel so it can copy the video on /start.",
        bold_lines=["✅ WELCOME VIDEO LINK SAVED!"],
        reply_markup=admin_panel_keyboard()
    )


def handle_admin_ban_user(message):
    if message.from_user.id != ADMIN_ID:
        return
    if not message.text or not message.text.strip().isdigit():
        sent = send_pro_message(ADMIN_ID, "❌ Send a valid numeric User ID:", reply_markup=back_to_home_keyboard())
        bot.register_next_step_handler(sent, handle_admin_ban_user)
        return

    target_id = int(message.text.strip())
    if target_id == ADMIN_ID:
        send_pro_message(ADMIN_ID, "❌ You cannot ban the main admin.", reply_markup=admin_panel_keyboard())
        return

    banned = get_banned_users()
    banned.add(target_id)
    studio_settings["banned_users"] = sorted(banned)
    save_settings()

    send_pro_message(
        ADMIN_ID,
        f"🚫 USER {target_id} HAS BEEN BANNED.",
        code_words=[str(target_id)],
        reply_markup=admin_panel_keyboard()
    )


def handle_admin_unban_user(message):
    if message.from_user.id != ADMIN_ID:
        return
    if not message.text or not message.text.strip().isdigit():
        sent = send_pro_message(ADMIN_ID, "❌ Send a valid numeric User ID:", reply_markup=back_to_home_keyboard())
        bot.register_next_step_handler(sent, handle_admin_unban_user)
        return

    target_id = int(message.text.strip())
    banned = get_banned_users()
    banned.discard(target_id)
    studio_settings["banned_users"] = sorted(banned)
    save_settings()

    send_pro_message(
        ADMIN_ID,
        f"✅ USER {target_id} HAS BEEN UNBANNED.",
        code_words=[str(target_id)],
        reply_markup=admin_panel_keyboard()
    )


def handle_admin_user_lookup(message):
    if message.from_user.id != ADMIN_ID:
        return
    if not message.text or not message.text.strip().isdigit():
        sent = send_pro_message(ADMIN_ID, "❌ Send a valid numeric User ID:", reply_markup=back_to_home_keyboard())
        bot.register_next_step_handler(sent, handle_admin_user_lookup)
        return

    target_id = int(message.text.strip())
    is_reg = target_id in registered_users
    is_ban = target_id in get_banned_users()
    user_posts = sum(1 for p in posts_db.values() if p.get("owner_id") == target_id)

    info = (
        f"🔍 USER REPORT: {target_id}\n\n"
        f"• Registered in Bot: {'YES' if is_reg else 'NO'}\n"
        f"• Ban Status: {'🚫 BANNED' if is_ban else '✅ ACTIVE'}\n"
        f"• Saved Posts Created: {user_posts}"
    )
    send_pro_message(
        ADMIN_ID,
        info,
        bold_lines=[f"🔍 USER REPORT: {target_id}"],
        code_words=[str(target_id)],
        reply_markup=admin_panel_keyboard()
    )


def handle_admin_add_emoji(message):
    if message.from_user.id != ADMIN_ID:
        return

    if not message.text or message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    parsed_pairs = parse_emoji_mapping_lines(message.text)
    if not parsed_pairs:
        sent = send_pro_message(
            ADMIN_ID,
            "❌ Invalid format! Use:\n✨ - 5211065583805673493",
            code_words=["✨ - 5211065583805673493"],
            reply_markup=back_to_home_keyboard()
        )
        bot.register_next_step_handler(sent, handle_admin_add_emoji)
        return

    added_count = 0
    pool_added = 0
    seen_emojis = set()

    for std_emj, cust_id in parsed_pairs:
        if std_emj not in seen_emojis:
            EXACT_EMOJI_MAP[std_emj] = cust_id
            custom_emoji_overrides[std_emj] = cust_id
            seen_emojis.add(std_emj)
            added_count += 1

        if cust_id not in ALL_PREMIUM_IDS:
            ALL_PREMIUM_IDS.append(cust_id)
            pool_added += 1

    save_custom_overrides()

    summary = (
        "✅ EMOJI MAPPINGS SAVED!\n\n"
        f"🎯 1:1 Emoji Mappings Updated: {added_count}\n"
        f"🎲 New IDs Added to Reroll Pool: {pool_added}\n"
        f"📦 Total Reroll Pool Size: {len(ALL_PREMIUM_IDS)}"
    )
    send_pro_message(
        ADMIN_ID,
        summary,
        bold_lines=["✅ EMOJI MAPPINGS SAVED!"],
        reply_markup=admin_panel_keyboard()
    )


def perform_broadcast(message):
    if message.from_user.id != ADMIN_ID:
        return

    if message.text and message.text.strip().startswith("/"):
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)
        return

    success = 0
    failed = 0
    blocked = []

    send_pro_message(ADMIN_ID, "⏳ Broadcast transmission started...")

    for user_id in list(registered_users):
        if is_user_banned(user_id):
            continue
        try:
            bot.copy_message(
                chat_id=user_id,
                from_chat_id=message.chat.id,
                message_id=message.message_id
            )
            success += 1
        except Exception as e:
            failed += 1
            if "blocked" in str(e).lower():
                blocked.append(user_id)
        time.sleep(0.04)

    for user_id in blocked:
        registered_users.discard(user_id)
    if blocked:
        save_users()

    report = (
        "📢 BMT BROADCAST REPORT\n\n"
        f"✅ Delivered: {success}\n"
        f"❌ Failed: {failed}\n"
        f"🚫 Removed Blocked: {len(blocked)}"
    )
    send_pro_message(
        ADMIN_ID,
        report,
        bold_lines=["📢 BMT BROADCAST REPORT"],
        reply_markup=admin_panel_keyboard()
    )


# ============================================================
# BOTTOM BUTTON ROUTER & FALLBACK HANDLER
# ============================================================

def route_bottom_button(message):
    txt = (message.text or "").strip()
    if txt == BTN_NORMAL_TO_PREM:
        start_normal_to_premium_flow(message.chat.id)
    elif txt == BTN_ID_TO_PREM:
        start_id_to_premium_flow(message.chat.id)
    elif txt == BTN_TEXT_FORMATTER:
        start_text_formatter_flow(message.chat.id)
    elif txt == BTN_MAKE_POST:
        start_make_post_flow(message.chat.id)
    elif txt == BTN_EMOJI_VAULT:
        start_emoji_vault_flow(message.chat.id)
    elif txt == BTN_EXTRA_TOOLS:
        start_more_premium_tools_flow(message.chat.id)
    elif txt == BTN_MY_PROFILE:
        start_user_stats_flow(message.chat.id, message.from_user.id)
    elif txt == BTN_ADMIN_PANEL and message.from_user.id == ADMIN_ID:
        start_admin_panel_flow(message.chat.id)
    else:
        render_home_dashboard(message.chat.id, message.from_user.id, send_bottom_kb=True)


@bot.message_handler(
    func=lambda m: True,
    content_types=["text", "photo", "document", "video", "audio", "voice", "sticker", "animation"]
)
def fallback_handler(message):
    if not check_join_or_send(message):
        return
    route_bottom_button(message)


# ============================================================
# STARTUP WITH FLASK SERVER & 409 CONFLICT RECOVERY
# ============================================================

if __name__ == "__main__":
    print("=" * 54)
    print("         BLACK MATRIX TRIBUNAL (BMT)")
    print("      ULTRA-PRO PREMIUM EMOJI & TEXT STUDIO")
    print(f"          DEVELOPER: {DEVELOPER}")
    print("=" * 54)

    start_flask_thread()

    while True:
        try:
            bot.remove_webhook()
            print("✅ Webhook cleared")
            print("🚀 BMT STUDIO IS ONLINE")

            bot.infinity_polling(
                skip_pending=True,
                timeout=30,
                long_polling_timeout=30,
                allowed_updates=["message", "callback_query", "inline_query"]
            )
            break
        except KeyboardInterrupt:
            print("BOT STOPPED")
            break
        except ApiTelegramException as api_err:
            if getattr(api_err, "error_code", None) == 409:
                logger.warning("409 Conflict detected (another getUpdates instance active). Retrying in 4 seconds...")
                try:
                    requests.get(
                        f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook",
                        params={"drop_pending_updates": False},
                        timeout=10
                    )
                except Exception:
                    pass
                time.sleep(4)
                continue
            logger.exception("Telegram API error")
            time.sleep(5)
        except Exception:
            logger.exception("Fatal bot error — restarting polling in 5 seconds...")
            time.sleep(5)
