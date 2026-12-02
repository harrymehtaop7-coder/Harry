import telebot, subprocess, os, zipfile, tempfile, shutil, sqlite3, logging, html
import threading, time, re, sys, atexit, requests, random, string, inspect
from telebot import types
from datetime import datetime, timedelta
import psutil

# ---------------- Flask keep-alive ----------------
from flask import Flask
from threading import Thread
app = Flask('')

@app.route('/')
def home():
    return "Marco File Host | harryvps.cyou"

def run_flask():
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 8080)))

def keep_alive():
    t = Thread(target=run_flask); t.daemon = True; t.start()
    print("Flask keep-alive started")

# ==================== CONFIG ====================
TOKEN         = '9178374338:AAGNeDRBamumd4GaXyPOaef5r00Pw1lRInU'
OWNER_ID      = 6666083091
ADMIN_ID      = 6666083091
YOUR_USERNAME = '@darkingop'
WEBSITE       = 'harryvps.cyou'

SHRINKME_API      = 'c164d9ba1a73e137d1d799925be134d66bd2a20b'
SHRINKME_BASE_URL = 'https://shrinkme.io/api'

REFERRAL_POINTS_PER_FILE    = 2
SHRINKME_TASK_POINTS        = 5
POINTS_TO_HOST_FILE         = 20

BASE_DIR        = os.path.abspath(os.path.dirname(__file__))
UPLOAD_BOTS_DIR = os.path.join(BASE_DIR, 'upload_bots')
IROTECH_DIR     = os.path.join(BASE_DIR, 'inf')
DATABASE_PATH   = os.path.join(IROTECH_DIR, 'bot_data.db')

FREE_USER_LIMIT       = 3
SUBSCRIBED_USER_LIMIT = 15
ADMIN_LIMIT           = 999
OWNER_LIMIT           = float('inf')

os.makedirs(UPLOAD_BOTS_DIR, exist_ok=True)
os.makedirs(IROTECH_DIR, exist_ok=True)
bot = telebot.TeleBot(TOKEN)

# Telegram Premium custom emoji pack supplied by the bot owner.
# IDs are applied to matching emoji in outgoing bot messages. Telegram's
# keyboard button labels themselves do not support message-entity formatting.
PREMIUM_EMOJI_FILE = os.path.join(IROTECH_DIR, 'premium_emoji_id.txt')
try:
    with open(PREMIUM_EMOJI_FILE, 'r', encoding='utf-8') as _ef:
        PREMIUM_EMOJI_ID = _ef.read().strip()
except OSError:
    PREMIUM_EMOJI_ID = ''

_CUSTOM_EMOJI_PAIRS = r'''🌟|6282759271046190506
👑|6284871407113344377
😃|6284990622520579771
✅|6285301234555426089
✅|6285002223227246256
🌕|6284979958116786100
😎|6284815452279414651
😂|6284957783200635394
👆|6285204151114667456
😁|6282932014630835315
🗓|6285279016689602958
🗓|6285150352354317219
🥺|6285166187898737282
🔣|6285315214673975495
💥|6285078884098511277
🎁|6282664382333720973
😈|6285014455294105536
🦆|6284978012496599272
☄️|6285236432088863707
🪩|6282579221722175257
😍|6285336045265359984
🥳|6284887109513778270
👍|6285320888325774117
👆|6284851680328554451
✅|6285116288968692520
🎊|6282767049231963638
👍|6285122018455065716
🐬|6283076312647079908
🙂|6284891881222445079
🎁|6282684061873870203
💀|6285084463261032503
❤️|6285097399702525396
👑|6285328937094485878
▶️|6284802919564843850
😎|6285297356199958150
🦖|6283036627149264407
🧐|6284828251281953871
💀|6282904114523281477
🤙|6284814593285952166
☠|6285125291220146149
➡️|6284897039478167099
🤩|6284790013188118405
🥳|6285255381484574812
😭|6284936995558921333
🎁|6285093620131305336
🎁|6284922719087629637
👹|6285074035080434871
🎁|6285288001761187965
🎁|6285324719436601392
😊|6282909186879657335
💲|6285003919739328080
🕺|6285151645139474092
💀|6285288186444780415
🌟|6284797615280231154
😏|6284992241723250115
😈|6284973292327544363
👀|6285161098362492428
✅|6285206483281911213
😊|6284966081077451634
🙂|6285092417540462370
🫦|6282798574291915404
📈|6285188195311163323
😞|6284932704886593453
🆒|6285176482935346798
🌟|6285257249795347884
🤦‍♂️|6285174541610129029
🌟|6282727703036566007
🌟|6284781835570386518
🤯|6285260737308792110
🌟|6284912677454091328
🌟|6285085433923639423
🌟|6282578521642505881
😝|6284993268220434203
⚔️|6287070748196476462
⚔️|6287256621496145055
⚔️|6287445960834422882
⚔️|6287489941299532247
⚔️|6287107745044764034
⚔️|6287397818546002449
⚔️|6287062553398875417
⚔️|6287264180638586235
🎁|6287208590876873284
🎁|6287077096158140280
🎁|6287469334046446296
🎁|6287542601893549111
🎁|6287543460887009254
🎁|6287029039769064553
🎁|6287457986742850991
🎁|6287202504908214970
🎁|6287056119537866035
🎁|6287556281364387668
🎁|6287416110811716070
🎁|6287374531233323675
🎁|6287399008251942247
🎁|6287110352089912181
🎁|6287041533828928831
🎁|6287190534834362798
🤫|6287541828799435926
➕|6287387643768477442
💎|6287311549832894532
⭐️|6287156114966451593
✨|6287263394659571002
👑|6287234090097710941
🔖|6287264550005773857
✉️|6287430301383660689
🔒|6287470261759383712
😮|6287565996580410880
📎|6287294485927827625
⚙️|6287194069592446133
🎮|6287503242813249579
🔈|6287173698562561664
⌛|6287360860352419162
⬇️|6287362994951165801
🎉|6287474217424263219
🎵|6287185097405765096
🆓|6287221973994968108
✏️|6287139008111711730
🚨|6287288619002500345
🛍|6287340978948805314
🏠|6287333711864143316
🚩|6287316940016849544
🗿|6287058348625892763
🗿|6287573899320235241
🗿|6287153542281040791
🗿|6287387020998219715
🗿|6287135812656043884
✅|6289741869962236795
✅|6289709365649741047
➡️|6287490267717048421
➡️|6287337925227058864
🤪|6289767566751568510
⚠️|6289507480711992374
⚠️|6289758491485672801
📈|6289806406140825972
📉|6289531249061009729
🆗|6287377022314354293
➡️|6289591593351517567
👈|6289302554937398407
‼️|6289468800236523987
☺️|6289521572499691333
😀|6289726803216962862
🙀|6287193876318917465
😲|6289384898050397046
🙏|6287512769050711838
😍|6287579650281444855
😊|6287362943411556813
😂|6289780528962868443
🤣|6289808240091861734
☹️|6289667382344422424
🤣|6289538331462079528
⬇️|6289734637237309657
💎|6289369852779959546
✅|6289340509563392935
✅|6289347463115445425
🚀|6289583858115417261
📈|6289535419474252964
📉|6289686864316077682
🤑|6287207173537666597
😄|6287382025951255107
😂|6289326503675040256
😎|6289353115292407331
👍|6287427406575704759
❤️‍🔥|6287046868178310696
😂|6287056686473549274
💰|6287285492266309031
💀|6289415920599174974
😎|6289553728919836690
😍|6289524385703272624
❤️‍🔥|6289615116887397037
🔠|6289351380125618608
✔️|6289343138083378444
⏰|6289672583549817763
😎|6287545462341768329
😶|6287282077767307906
🚀|6289727022260294842
🥳|6289472390829183752
👑|6287298815254860262
✔️|6289487350200276102
❌|6289539216225342721
😊|6289803103310975398
🤡|6289682376075253233
➡️|6289576591030752038
➡️|6289575242411021132
➡️|6289818517948601439
➡️|6289308877129257207
⬆️|6289526601906394310
⬆️|6289288965660874112
⬆️|6287289327672104306
🤩|6289366653029324111
🤩|6289817242343314581
👍|6287294692086257187
🤩|6289309267971283595
💸|6296299039482712889
🤴|6294023226506875890
✅|6293982355598087848
🆕|6294137030255317610
🤖|6294256559195166019
🟥|6294012815506151489
🔤|6293795885297964575
🔤|6296076650371093018'''
CUSTOM_EMOJI_IDS = {}
for _line in _CUSTOM_EMOJI_PAIRS.splitlines():
    if '|' in _line:
        _glyph, _emoji_id = _line.split('|', 1)
        CUSTOM_EMOJI_IDS.setdefault(_glyph, []).append(_emoji_id)
# Match both emoji presentation forms (with and without U+FE0F).
for _glyph, _ids in list(CUSTOM_EMOJI_IDS.items()):
    _plain = _glyph.replace('\ufe0f', '')
    if _plain and _plain != _glyph:
        CUSTOM_EMOJI_IDS.setdefault(_plain, []).extend(_ids)
_CUSTOM_EMOJI_CURSOR = {key: 0 for key in CUSTOM_EMOJI_IDS}
_CUSTOM_EMOJI_LOCK = threading.Lock()


def _next_custom_emoji_id(glyph):
    ids = CUSTOM_EMOJI_IDS.get(glyph)
    if not ids:
        return None
    with _CUSTOM_EMOJI_LOCK:
        pos = _CUSTOM_EMOJI_CURSOR[glyph]
        _CUSTOM_EMOJI_CURSOR[glyph] = (pos + 1) % len(ids)
        return ids[pos]


def _emoji_tokens(text):
    """Return emoji-like grapheme tokens without splitting joined emoji."""
    # The ranges cover common Unicode emoji blocks and emoji-style symbols.
    pattern = re.compile(
        r'(?:'
        r'[\U0001F1E6-\U0001F1FF]{2}'
        r'|[\U0001F000-\U0001FAFF]'
        r'|[\u2600-\u27BF]'
        r')(?:\ufe0f|\ufe0e)?(?:[\U0001F3FB-\U0001F3FF])?'
        r'(?:\u200d(?:[\U0001F000-\U0001FAFF]|[\u2600-\u27BF])(?:\ufe0f)?)*'
        r'(?:\u20e3)?'
    )
    return pattern


# Use the closest available supplied Premium emoji for common unsupported glyphs.
# If there is no exact or sensible match, use the supplied Premium star.
_EMOJI_ALIASES = {
    '🔓': '🔒', '🔑': '🔒', '🛡️': '⚔️', '🛡': '⚔️',
    '📞': '✉️', '📄': '✉️', '📜': '✉️', '📤': '⬇️',
    '🔴': '🟥', '🟢': '✅', '⚡': '💥', '🔍': '🧐',
    '💳': '💰', '📊': '📈', '📉': '📉', '📦': '🎁',
    '📂': '📎', '🗂️': '📎', '🗂': '📎', '📋': '📎',
    '👤': '👑', '👥': '👑', '📢': '🚨', '🆔': '🔖',
    '🔗': '🔖', '🔄': '➡️', '🔙': '⬅️', '⏳': '⌛',
    '🗑️': '❌', '🗑': '❌', '🔥': '💥', '➖': '➕',
    '⬅': '⬅️', '⬅️': '⬅️', '📈': '📈',
}


def _premium_emoji_for_glyph(glyph):
    emoji_id = _next_custom_emoji_id(glyph)
    if emoji_id:
        return emoji_id, glyph
    alias = _EMOJI_ALIASES.get(glyph)
    if alias:
        emoji_id = _next_custom_emoji_id(alias)
        if emoji_id:
            return emoji_id, alias
    # Always use a supplied Premium emoji instead of leaving ordinary Unicode.
    return '6282759271046190506', '🌟'


def _premium_id_for_glyph(glyph):
    return _premium_emoji_for_glyph(glyph)[0]


def _premiumize_text(value):
    """Replace every emoji in outgoing text with a Premium custom emoji entity."""
    if not isinstance(value, str) or not value:
        return value
    protected = re.compile(
        r'(<code\b[^>]*>.*?</code>|<pre\b[^>]*>.*?</pre>|<tg-emoji\b[^>]*>.*?</tg-emoji>)',
        re.I | re.S
    )
    chunks = protected.split(value)
    emoji_pattern = _emoji_tokens(value)
    for i in range(0, len(chunks), 2):
        def replace(match):
            glyph = match.group(0)
            emoji_id, display_glyph = _premium_emoji_for_glyph(glyph)
            return f'<tg-emoji emoji-id="{emoji_id}">{display_glyph}</tg-emoji>'
        chunks[i] = emoji_pattern.sub(replace, chunks[i])
    # Telegram does not allow custom-emoji entities inside code/pre blocks.
    # Strip emoji there rather than leak ordinary Unicode emoji.
    for i in range(1, len(chunks), 2):
        chunks[i] = emoji_pattern.sub('', chunks[i])
    return ''.join(chunks)


def _clean_button_label(label):
    """Button labels cannot contain custom-emoji entities; move emoji to the native icon."""
    label = str(label)
    pattern = _emoji_tokens(label)
    found = pattern.findall(label)
    icon_id = _premium_id_for_glyph(found[0]) if found else '6282759271046190506'
    clean = pattern.sub('', label).strip()
    return (clean or ' ', icon_id)


def _install_premium_text_support():
    """Convert outgoing bot text/captions; never retry with plain emoji text."""
    def wrap_method(method_name, text_arg_name, parse_mode_arg_name='parse_mode'):
        original = getattr(bot, method_name, None)
        if not callable(original) or getattr(original, '_premium_wrapped', False):
            return
        try:
            signature = inspect.signature(original)
        except (TypeError, ValueError):
            return

        def wrapped(*args, **kwargs):
            try:
                bound = signature.bind_partial(*args, **kwargs)
                original_text = bound.arguments.get(text_arg_name)
                if not isinstance(original_text, str):
                    return original(*args, **kwargs)
                current_mode = bound.arguments.get(parse_mode_arg_name)
                if current_mode not in (None, 'HTML', 'html'):
                    return original(*args, **kwargs)
                converted = _premiumize_text(original_text)
                if converted == original_text:
                    return original(*args, **kwargs)
                bound.arguments[text_arg_name] = converted
                if current_mode is None and parse_mode_arg_name in signature.parameters:
                    bound.arguments[parse_mode_arg_name] = 'HTML'
                return original(*bound.args, **bound.kwargs)
            except TypeError:
                return original(*args, **kwargs)

        wrapped._premium_wrapped = True
        setattr(bot, method_name, wrapped)

    wrap_method('send_message', 'text')
    wrap_method('edit_message_text', 'text')
    wrap_method('edit_message_caption', 'caption')
    for method_name in ('send_document', 'send_photo', 'send_video',
                        'send_animation', 'send_audio', 'send_voice'):
        wrap_method(method_name, 'caption')


_install_premium_text_support()


def _button_style(label):
    t = str(label).lower()
    if any(word in t for word in ('delete', 'remove', 'cancel', 'stop', 'lock bot', '🔒 lock')):
        return 'danger'
    if any(word in t for word in ('start', 'install', 'upload', 'verify', 'confirm', 'add ', 'unlock', 'run all', 'joined')):
        return 'success'
    return 'primary'


def ib(label, **kwargs):
    """Create an inline button with Premium icon and no Unicode emoji in its label."""
    clean_label, emoji_id = _clean_button_label(label)
    style = kwargs.pop('style', None) or _button_style(label)
    extra = {'style': style, 'icon_custom_emoji_id': emoji_id}
    try:
        return types.InlineKeyboardButton(clean_label, **kwargs, **extra)
    except TypeError:
        # Older Telegram libraries cannot display custom icons; never put normal
        # emoji back into the button label as a fallback.
        return types.InlineKeyboardButton(clean_label, **kwargs)


def kb(label, **kwargs):
    """Create a reply-keyboard button with Premium icon and no Unicode emoji label."""
    clean_label, emoji_id = _clean_button_label(label)
    style = kwargs.pop('style', None) or _button_style(label)
    extra = {'style': style, 'icon_custom_emoji_id': emoji_id}
    try:
        return types.KeyboardButton(clean_label, **kwargs, **extra)
    except (TypeError, AttributeError):
        try:
            return types.KeyboardButton(clean_label, **kwargs)
        except TypeError:
            return types.KeyboardButton(clean_label)

EMOJI = {
    'rocket':'🚀','star':'⭐','crown':'👑','shield':'🛡️','lock':'🔒','unlock':'🔓',
    'upload':'📤','folder':'📂','bolt':'⚡','chart':'📊','gift':'🎁','diamond':'💎',
    'phone':'📞','globe':'🌐','card':'💳','megaphone':'📢','play':'🟢','stop':'🔴',
    'check':'✅','cross':'❌','warn':'⚠️','trash':'🗑️','scroll':'📜','refresh':'🔄',
    'hourglass':'⏳','fire':'🔥','party':'🎉','sparkle':'✨','key':'🔑','robot':'🤖'
}


def pe(name):
    glyph = EMOJI.get(name, '🌟')
    emoji_id, premium_glyph = _premium_emoji_for_glyph(glyph)
    return f'<tg-emoji emoji-id="{emoji_id}">{premium_glyph}</tg-emoji>' 

# ============ State ============
bot_scripts         = {}
user_subscriptions  = {}
user_files          = {}
active_users        = set()
admin_ids           = {ADMIN_ID, OWNER_ID}
bot_locked          = False
user_referral_points = {}
user_referral_count  = {}
user_referral_by     = {}
pending_referrals     = {}
required_channels    = {}
user_file_hosting    = {}

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# ============ Reply keyboards ============
USER_BTNS = [
    ["🌐 Website", "📤 Upload File"],
    ["📦 Install Package", "📂 Check Files"],
    ["⚡ Bot Speed", "🎁 Refer & Earn"],
    ["📊 Statistics", "💎 My Points"],
    ["📞 Contact Owner"],
]
ADMIN_BTNS = [
    ["🌐 Website", "📤 Upload File"],
    ["📦 Install Package", "📂 Check Files"],
    ["⚡ Bot Speed", "🎁 Refer & Earn"],
    ["📊 Statistics", "💎 My Points"],
    ["💳 Subscriptions", "📞 Contact Owner"],
    ["📢 Broadcast", "🔒 Lock Bot"],
    ["🟢 Running All Code", "📢 Manage Channels"],
    ["👑 Admin Panel"],
]

# ============ DB ============
def init_db():
    conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False); c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS subscriptions(user_id INTEGER PRIMARY KEY, expiry TEXT)')
    c.execute('''CREATE TABLE IF NOT EXISTS user_files(
                 user_id INTEGER, file_name TEXT, file_type TEXT,
                 PRIMARY KEY(user_id, file_name))''')
    c.execute('CREATE TABLE IF NOT EXISTS active_users(user_id INTEGER PRIMARY KEY)')
    c.execute('CREATE TABLE IF NOT EXISTS admins(user_id INTEGER PRIMARY KEY)')
    c.execute('''CREATE TABLE IF NOT EXISTS referral_points(
                 user_id INTEGER PRIMARY KEY, points INTEGER DEFAULT 0,
                 referral_count INTEGER DEFAULT 0)''')
    c.execute('CREATE TABLE IF NOT EXISTS referral_by(user_id INTEGER PRIMARY KEY, referrer_id INTEGER)')
    c.execute('CREATE TABLE IF NOT EXISTS referral_pending(user_id INTEGER PRIMARY KEY, referrer_id INTEGER)')
    c.execute('CREATE TABLE IF NOT EXISTS shrink_tasks(token TEXT PRIMARY KEY, user_id INTEGER NOT NULL, claimed INTEGER DEFAULT 0)')
    c.execute('''CREATE TABLE IF NOT EXISTS required_channels(
                 channel_id TEXT PRIMARY KEY, username TEXT, title TEXT, invite_link TEXT)''')
    # Upgrade older databases without losing configured channels.
    cols = [r[1] for r in c.execute('PRAGMA table_info(required_channels)').fetchall()]
    if 'invite_link' not in cols:
        c.execute('ALTER TABLE required_channels ADD COLUMN invite_link TEXT')
    c.execute('''CREATE TABLE IF NOT EXISTS channel_join_requests(
                 channel_id TEXT, user_id INTEGER, PRIMARY KEY(channel_id,user_id))''')
    c.execute('''CREATE TABLE IF NOT EXISTS file_hosting(
                 user_id INTEGER, file_name TEXT, expires TEXT, uses_points INTEGER,
                 PRIMARY KEY(user_id, file_name))''')
    c.execute('INSERT OR IGNORE INTO admins(user_id) VALUES(?)', (OWNER_ID,))
    if ADMIN_ID != OWNER_ID:
        c.execute('INSERT OR IGNORE INTO admins(user_id) VALUES(?)', (ADMIN_ID,))
    conn.commit(); conn.close()

def load_data():
    conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False); c = conn.cursor()
    for uid, exp in c.execute('SELECT user_id, expiry FROM subscriptions').fetchall():
        try: user_subscriptions[uid] = {'expiry': datetime.fromisoformat(exp)}
        except: pass
    for uid, fn, ft in c.execute('SELECT user_id,file_name,file_type FROM user_files').fetchall():
        user_files.setdefault(uid, []).append((fn, ft))
    active_users.update(r[0] for r in c.execute('SELECT user_id FROM active_users').fetchall())
    admin_ids.update(r[0] for r in c.execute('SELECT user_id FROM admins').fetchall())
    for uid, p, rc in c.execute('SELECT user_id,points,referral_count FROM referral_points').fetchall():
        user_referral_points[uid] = p; user_referral_count[uid] = rc
    for uid, rid in c.execute('SELECT user_id,referrer_id FROM referral_by').fetchall():
        user_referral_by[uid] = rid
    for uid, rid in c.execute('SELECT user_id,referrer_id FROM referral_pending').fetchall():
        pending_referrals[uid] = rid
    for cid, un, ti, link in c.execute('SELECT channel_id,username,title,invite_link FROM required_channels').fetchall():
        required_channels[cid] = {'username': un, 'title': ti, 'invite_link': link or ''}
    for uid, fn, ex, up in c.execute('SELECT user_id,file_name,expires,uses_points FROM file_hosting').fetchall():
        user_file_hosting.setdefault(uid, {})[fn] = {
            'expires': datetime.fromisoformat(ex), 'uses_points': bool(up)}
    conn.close()

init_db(); load_data()

# ============ Helpers ============
def get_user_folder(uid):
    f = os.path.join(UPLOAD_BOTS_DIR, str(uid)); os.makedirs(f, exist_ok=True); return f

def get_user_file_limit(uid):
    if uid == OWNER_ID: return OWNER_LIMIT
    if uid in admin_ids: return ADMIN_LIMIT
    if uid in user_subscriptions and user_subscriptions[uid]['expiry'] > datetime.now():
        return SUBSCRIBED_USER_LIMIT
    return FREE_USER_LIMIT

def get_user_file_count(uid): return len(user_files.get(uid, []))
def get_user_points(uid):     return user_referral_points.get(uid, 0)

def referral_link(uid):
    try: uname = bot.get_me().username
    except: uname = 'MarcoFileHostBot'
    return f"https://t.me/{uname}?start=ref_{uid}"

def shrinkme_shorten(url, alias=None):
    try:
        p = {'api': SHRINKME_API, 'url': url}
        if alias: p['alias'] = alias
        r = requests.get(SHRINKME_BASE_URL, params=p, timeout=30).json()
        return r.get('shortenedUrl', url) if r.get('status') == 'success' else url
    except Exception as e:
        logger.error(f"ShrinkMe error: {e}"); return url

def create_file_download_link(uid, fn):
    tok = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
    raw = f"https://{WEBSITE}/download/{uid}/{tok}"
    return shrinkme_shorten(raw, alias=f"file{tok[:8]}")

def check_channel_membership(uid):
    if not required_channels: return True, []
    missing = []
    for cid, info in required_channels.items():
        try:
            m = bot.get_chat_member(cid, uid)
            if m.status in ('left', 'kicked', 'restricted'):
                # A recorded join request counts as joined for this bot's gate.
                with DBLOCK:
                    db = _db(); cur = db.cursor()
                    cur.execute('SELECT 1 FROM channel_join_requests WHERE channel_id=? AND user_id=?', (str(cid), uid))
                    requested = cur.fetchone() is not None
                    db.close()
                if not requested:
                    missing.append({'id': cid, **info})
        except Exception as e:
            logger.warning(f"Channel check failed for {cid}: {e}")
            # On API failure, accept only a previously received join-request update.
            with DBLOCK:
                db = _db(); cur = db.cursor()
                cur.execute('SELECT 1 FROM channel_join_requests WHERE channel_id=? AND user_id=?', (str(cid), uid))
                requested = cur.fetchone() is not None
                db.close()
            if not requested:
                missing.append({'id': cid, **info})
    return len(missing) == 0, missing

def send_join_required(chat_id, missing):
    mk = types.InlineKeyboardMarkup(row_width=1)
    for ch in missing:
        uname = ch.get('username') or ''
        invite = ch.get('invite_link') or (f"https://t.me/{uname.replace('@','')}" if uname else '')
        title = ch.get('title') or uname or 'Channel'
        if invite:
            mk.add(ib(f"📢 Join {title}", url=invite))
        else:
            mk.add(ib(f"📢 {title} (link unavailable)", callback_data=f"noinvite_{ch['id']}"))
    mk.add(ib("✅ I Joined — Verify", callback_data='verify_join'))
    txt = f"{pe('warn')} <b>Join Required Channels</b>\n\n"
    for ch in missing:
        txt += f"• {ch.get('title', ch.get('username','Channel'))}\n"
    txt += "\nAfter joining, tap <b>Verify</b>."
    bot.send_message(chat_id, txt, reply_markup=mk, parse_mode='HTML')

def is_bot_running(owner, fn):
    k = f"{owner}_{fn}"; info = bot_scripts.get(k)
    if not info or not info.get('process'): return False
    try:
        p = psutil.Process(info['process'].pid)
        run = p.is_running() and p.status() != psutil.STATUS_ZOMBIE
        if not run:
            try:
                if 'log_file' in info and not info['log_file'].closed: info['log_file'].close()
            except: pass
            bot_scripts.pop(k, None)
        return run
    except psutil.NoSuchProcess:
        try:
            if 'log_file' in info and not info['log_file'].closed: info['log_file'].close()
        except: pass
        bot_scripts.pop(k, None); return False
    except: return False

def kill_tree(info):
    try:
        if 'log_file' in info and hasattr(info['log_file'], 'close') and not info['log_file'].closed:
            try: info['log_file'].close()
            except: pass
        p = info.get('process')
        if p and getattr(p, 'pid', None):
            try:
                par = psutil.Process(p.pid); kids = par.children(recursive=True)
                for k in kids:
                    try: k.terminate()
                    except: pass
                psutil.wait_procs(kids, timeout=1)
                for k in kids:
                    if k.is_running():
                        try: k.kill()
                        except: pass
                try:
                    par.terminate()
                    try: par.wait(timeout=1)
                    except psutil.TimeoutExpired: par.kill()
                except: pass
            except psutil.NoSuchProcess: pass
    except Exception as e:
        logger.error(f"kill_tree: {e}")

# ============ DB ops ============
DBLOCK = threading.Lock()
def _db(): return sqlite3.connect(DATABASE_PATH, check_same_thread=False)

def save_user_file(uid, fn, ft='py'):
    with DBLOCK:
        c = _db().cursor()
        c.execute('INSERT OR REPLACE INTO user_files(user_id,file_name,file_type) VALUES(?,?,?)',(uid,fn,ft))
        c.connection.commit(); c.connection.close()
        user_files.setdefault(uid, [])
        user_files[uid] = [(a,b) for a,b in user_files[uid] if a!=fn]; user_files[uid].append((fn,ft))

def remove_user_file_db(uid, fn):
    with DBLOCK:
        c = _db().cursor()
        c.execute('DELETE FROM user_files WHERE user_id=? AND file_name=?', (uid, fn))
        c.execute('DELETE FROM file_hosting WHERE user_id=? AND file_name=?', (uid, fn))
        c.connection.commit(); c.connection.close()
        if uid in user_files:
            user_files[uid] = [f for f in user_files[uid] if f[0]!=fn]
            if not user_files[uid]: user_files.pop(uid, None)
        user_file_hosting.get(uid, {}).pop(fn, None)

def add_active_user(uid):
    active_users.add(uid)
    with DBLOCK:
        c = _db().cursor(); c.execute('INSERT OR IGNORE INTO active_users(user_id) VALUES(?)',(uid,))
        c.connection.commit(); c.connection.close()

def save_subscription(uid, exp):
    with DBLOCK:
        c = _db().cursor()
        c.execute('INSERT OR REPLACE INTO subscriptions(user_id,expiry) VALUES(?,?)',(uid,exp.isoformat()))
        c.connection.commit(); c.connection.close()
        user_subscriptions[uid] = {'expiry': exp}

def remove_subscription_db(uid):
    with DBLOCK:
        c = _db().cursor(); c.execute('DELETE FROM subscriptions WHERE user_id=?',(uid,))
        c.connection.commit(); c.connection.close(); user_subscriptions.pop(uid, None)

def add_admin_db(aid):
    with DBLOCK:
        c = _db().cursor(); c.execute('INSERT OR IGNORE INTO admins(user_id) VALUES(?)',(aid,))
        c.connection.commit(); c.connection.close(); admin_ids.add(aid)

def remove_admin_db(aid):
    if aid == OWNER_ID: return False
    with DBLOCK:
        c = _db().cursor(); c.execute('DELETE FROM admins WHERE user_id=?',(aid,))
        ok = c.rowcount > 0; c.connection.commit(); c.connection.close()
        if ok: admin_ids.discard(aid)
        return ok

def add_points(uid, p):
    with DBLOCK:
        cur = user_referral_points.get(uid,0); new = cur + p
        rc = user_referral_count.get(uid,0)
        c = _db().cursor()
        c.execute('INSERT OR REPLACE INTO referral_points(user_id,points,referral_count) VALUES(?,?,?)',
                  (uid, new, rc))
        c.connection.commit(); c.connection.close()
        user_referral_points[uid] = new

def deduct_points(uid, p):
    with DBLOCK:
        cur = user_referral_points.get(uid,0)
        if cur < p: return False
        new = cur - p; rc = user_referral_count.get(uid,0)
        c = _db().cursor()
        c.execute('INSERT OR REPLACE INTO referral_points(user_id,points,referral_count) VALUES(?,?,?)',
                  (uid, new, rc))
        c.connection.commit(); c.connection.close()
        user_referral_points[uid] = new
        return True

def save_pending_referral(uid, ref):
    if not ref or ref == uid or uid in user_referral_by or uid in pending_referrals:
        return False
    with DBLOCK:
        c = _db().cursor()
        c.execute('INSERT OR IGNORE INTO referral_pending(user_id,referrer_id) VALUES(?,?)', (uid, ref))
        c.connection.commit(); c.connection.close()
    pending_referrals[uid] = ref
    return True

def complete_referral(uid):
    ref = pending_referrals.get(uid)
    if not ref or uid in user_referral_by or ref == uid:
        return False
    with DBLOCK:
        c = _db().cursor()
        c.execute('INSERT OR IGNORE INTO referral_by(user_id,referrer_id) VALUES(?,?)', (uid, ref))
        if c.rowcount != 1:
            c.execute('DELETE FROM referral_pending WHERE user_id=?', (uid,))
            c.connection.commit(); c.connection.close()
            pending_referrals.pop(uid, None)
            return False
        rc = user_referral_count.get(ref, 0) + 1
        pts = user_referral_points.get(ref, 0) + REFERRAL_POINTS_PER_FILE
        c.execute('INSERT OR REPLACE INTO referral_points(user_id,points,referral_count) VALUES(?,?,?)', (ref, pts, rc))
        c.execute('DELETE FROM referral_pending WHERE user_id=?', (uid,))
        c.connection.commit(); c.connection.close()
    user_referral_by[uid] = ref
    pending_referrals.pop(uid, None)
    user_referral_count[ref] = rc
    user_referral_points[ref] = pts
    try:
        bot.send_message(ref, f"🎉 Successful referral! You earned {REFERRAL_POINTS_PER_FILE} points. Total: {pts}")
    except Exception as e:
        logger.warning(f"Referral notification failed: {e}")
    return True

def create_shrink_task(uid):
    if not SHRINKME_API:
        raise RuntimeError('Set SHRINKME_API environment variable to enable ShrinkMe tasks.')
    token = ''.join(random.choices(string.ascii_letters + string.digits, k=18))
    with DBLOCK:
        c = _db().cursor()
        c.execute('INSERT INTO shrink_tasks(token,user_id,claimed) VALUES(?,?,0)', (token, uid))
        c.connection.commit(); c.connection.close()
    try:
        uname = bot.get_me().username
    except Exception:
        uname = 'MarcoFileHostBot'
    target = f"https://t.me/{uname}?start=task_{token}"
    return shrinkme_shorten(target, alias=f"earn{token[:8]}")

def claim_shrink_task(uid, token):
    with DBLOCK:
        c = _db().cursor()
        c.execute('UPDATE shrink_tasks SET claimed=1 WHERE token=? AND user_id=? AND claimed=0', (token, uid))
        claimed = c.rowcount == 1
        c.connection.commit(); c.connection.close()
    if claimed:
        add_points(uid, SHRINKME_TASK_POINTS)
    return claimed

def add_channel_db(cid, un, ti, invite_link=''):
    with DBLOCK:
        c = _db().cursor()
        c.execute('INSERT OR REPLACE INTO required_channels(channel_id,username,title,invite_link) VALUES(?,?,?,?)',
                  (str(cid), un, ti, invite_link or ''))
        c.connection.commit(); c.connection.close()
        required_channels[str(cid)] = {'username': un, 'title': ti, 'invite_link': invite_link or ''}

def remove_channel_db(cid):
    with DBLOCK:
        c = _db().cursor()
        c.execute('DELETE FROM required_channels WHERE channel_id=?', (str(cid),))
        c.connection.commit(); c.connection.close()
        required_channels.pop(str(cid), None)

def save_file_hosting(uid, fn, exp, up):
    with DBLOCK:
        c = _db().cursor()
        c.execute('INSERT OR REPLACE INTO file_hosting(user_id,file_name,expires,uses_points) VALUES(?,?,?,?)',
                  (uid, fn, exp.isoformat(), 1 if up else 0))
        c.connection.commit(); c.connection.close()
        user_file_hosting.setdefault(uid, {})[fn] = {'expires': exp, 'uses_points': up}

# ============ Auto-install / run ============
PKG_MAP = {
    'telebot':'pyTelegramBotAPI','telegram':'python-telegram-bot','aiogram':'aiogram',
    'pyrogram':'pyrogram','telethon':'telethon','bs4':'beautifulsoup4','requests':'requests',
    'pillow':'Pillow','cv2':'opencv-python','yaml':'PyYAML','dotenv':'python-dotenv',
    'dateutil':'python-dateutil','flask':'Flask','django':'Django','sqlalchemy':'SQLAlchemy',
    'psutil':'psutil',
    'asyncio':None,'json':None,'datetime':None,'os':None,'sys':None,'re':None,'time':None,
    'math':None,'random':None,'logging':None,'threading':None,'subprocess':None,
    'zipfile':None,'tempfile':None,'shutil':None,'sqlite3':None,'atexit':None,
}

def install_pip(mod, msg):
    pkg = PKG_MAP.get(mod.lower(), mod)
    if pkg is None: return False
    bot.reply_to(msg, f"{pe('rocket')} Installing <code>{pkg}</code>...", parse_mode='HTML')
    r = subprocess.run([sys.executable,'-m','pip','install',pkg],
                       capture_output=True,text=True,encoding='utf-8',errors='ignore')
    if r.returncode == 0:
        bot.reply_to(msg, f"{pe('check')} <code>{pkg}</code> installed.", parse_mode='HTML'); return True
    bot.reply_to(msg, f"{pe('cross')} Failed:\n<pre>{(r.stderr or r.stdout)[:3000]}</pre>", parse_mode='HTML')
    return False

def install_npm(mod, folder, msg):
    bot.reply_to(msg, f"{pe('rocket')} Installing <code>{mod}</code>...", parse_mode='HTML')
    try:
        r = subprocess.run(['npm','install',mod], capture_output=True,text=True,
                           cwd=folder,encoding='utf-8',errors='ignore')
        if r.returncode == 0:
            bot.reply_to(msg, f"{pe('check')} <code>{mod}</code> installed.", parse_mode='HTML'); return True
        bot.reply_to(msg, f"{pe('cross')} Failed:\n<pre>{(r.stderr or r.stdout)[:3000]}</pre>", parse_mode='HTML')
    except FileNotFoundError:
        bot.reply_to(msg, "npm not found.")
    return False

def start_long(cmd, cwd, log_path, key, owner, fn, msg, ftype):
    try: log = open(log_path,'w',encoding='utf-8',errors='ignore')
    except Exception as e:
        bot.reply_to(msg, f"Log error: {e}"); return
    try:
        si, cf = None, 0
        if os.name == 'nt':
            si = subprocess.STARTUPINFO(); si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            si.wShowWindow = subprocess.SW_HIDE
        p = subprocess.Popen(cmd, cwd=cwd, stdout=log, stderr=log,
                             stdin=subprocess.PIPE, startupinfo=si, creationflags=cf,
                             encoding='utf-8', errors='ignore')
        bot_scripts[key] = {'process':p, 'log_file':log, 'file_name':fn,
                            'chat_id':msg.chat.id, 'script_owner_id':owner,
                            'start_time':datetime.now(), 'user_folder':cwd,
                            'type':ftype, 'script_key':key}
        bot.reply_to(msg, f"{pe('check')} {ftype.upper()} '<code>{fn}</code>' started (PID {p.pid})",
                     parse_mode='HTML')
    except Exception as e:
        try: log.close()
        except: pass
        bot.reply_to(msg, f"Start failed: {e}")

def run_script(path, owner, folder, fn, msg, attempt=1):
    if attempt > 2: bot.reply_to(msg, f"Failed twice: {fn}"); return
    key = f"{owner}_{fn}"
    if not os.path.exists(path):
        bot.reply_to(msg, f"Missing: {fn}"); remove_user_file_db(owner, fn); return
    if attempt == 1:
        cp = None
        try:
            cp = subprocess.Popen([sys.executable, path], cwd=folder,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, encoding='utf-8', errors='ignore')
            _, err = cp.communicate(timeout=5)
            if cp.returncode != 0 and err:
                m = re.search(r"ModuleNotFoundError: No module named '(.+?)'", err)
                if m:
                    mod = m.group(1).strip().strip("'\"")
                    if install_pip(mod, msg):
                        threading.Thread(target=run_script,
                            args=(path, owner, folder, fn, msg, attempt+1)).start()
                    return
                bot.reply_to(msg, f"{pe('cross')} <pre>{err[:800]}</pre>", parse_mode='HTML'); return
        except subprocess.TimeoutExpired:
            if cp and cp.poll() is None: cp.kill(); cp.communicate()
        finally:
            if cp and cp.poll() is None: cp.kill(); cp.communicate()
    log = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
    start_long([sys.executable, '-u', path], folder, log, key, owner, fn, msg, 'py')

def run_js(path, owner, folder, fn, msg, attempt=1):
    if attempt > 2: bot.reply_to(msg, f"Failed twice: {fn}"); return
    key = f"{owner}_{fn}"
    if not os.path.exists(path):
        bot.reply_to(msg, f"Missing: {fn}"); remove_user_file_db(owner, fn); return
    if attempt == 1:
        cp = None
        try:
            cp = subprocess.Popen(['node', path], cwd=folder,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, encoding='utf-8', errors='ignore')
            _, err = cp.communicate(timeout=5)
            if cp.returncode != 0 and err:
                m = re.search(r"Cannot find module '(.+?)'", err)
                if m:
                    mod = m.group(1).strip().strip("'\"")
                    if not mod.startswith('.') and not mod.startswith('/'):
                        if install_npm(mod, folder, msg):
                            threading.Thread(target=run_js,
                                args=(path, owner, folder, fn, msg, attempt+1)).start()
                        return
                bot.reply_to(msg, f"{pe('cross')} <pre>{err[:800]}</pre>", parse_mode='HTML'); return
        except subprocess.TimeoutExpired:
            if cp and cp.poll() is None: cp.kill(); cp.communicate()
        except FileNotFoundError:
            bot.reply_to(msg, "node not found."); return
        finally:
            if cp and cp.poll() is None: cp.kill(); cp.communicate()
    log = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
    start_long(['node', path], folder, log, key, owner, fn, msg, 'js')

# ============ Menus ============
def main_menu(uid):
    m = types.InlineKeyboardMarkup(row_width=2)
    m.row(ib('🌐 Website', url=f'https://{WEBSITE}'),
          ib('📞 Contact', url=f'https://t.me/{YOUR_USERNAME.replace("@","")}'))
    m.row(ib('📤 Upload', callback_data='upload'),
          ib('📂 My Files', callback_data='check_files'))
    m.row(ib('⚡ Speed', callback_data='speed'),
          ib('📊 Stats', callback_data='stats'))
    m.row(ib('🎁 Refer & Earn', callback_data='refer'),
          ib('💎 My Points', callback_data='my_points'))
    m.row(ib('🔗 Earn 5 Points (ShrinkMe)', callback_data='earn_shrink'))
    if uid in admin_ids:
        m.row(ib('💳 Subs', callback_data='subscription'),
              ib('📢 Broadcast', callback_data='broadcast'))
        m.row(ib('🔒 Lock' if not bot_locked else '🔓 Unlock',
                                          callback_data='lock_bot' if not bot_locked else 'unlock_bot'),
              ib('🟢 Run All', callback_data='run_all_scripts'))
        m.row(ib('📢 Channels', callback_data='manage_channels'),
              ib('👑 Admin Panel', callback_data='admin_panel'))
    return m

def reply_kb(uid):
    m = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    for row in (ADMIN_BTNS if uid in admin_ids else USER_BTNS):
        m.add(*[kb(t) for t in row])
    return m

def control_kb(owner, fn, running=True):
    m = types.InlineKeyboardMarkup(row_width=2)
    if running:
        m.row(ib("🔴 Stop", callback_data=f'stop_{owner}_{fn}'),
              ib("🔄 Restart", callback_data=f'restart_{owner}_{fn}'))
    else:
        m.row(ib("🟢 Start", callback_data=f'start_{owner}_{fn}'),
              ib("🔄 Restart", callback_data=f'restart_{owner}_{fn}'))
    m.row(ib("🗑️ Delete", callback_data=f'delete_{owner}_{fn}'),
          ib("📜 Logs", callback_data=f'logs_{owner}_{fn}'))
    m.add(ib("🔙 Back", callback_data='check_files'))
    return m

def admin_panel_kb():
    m = types.InlineKeyboardMarkup(row_width=2)
    m.row(ib('➕ Add Admin', callback_data='add_admin'),
          ib('➖ Remove Admin', callback_data='remove_admin'))
    m.row(ib('📋 List Admins', callback_data='list_admins'),
          ib('📊 Stats', callback_data='stats'))
    m.add(ib('🗂️ All Hosted Files', callback_data='af_users_0'))
    # One-tap global bot lock/unlock control for admins.
    m.add(ib(
        '🔓 Unlock Bot' if bot_locked else '🔒 Lock Bot',
        callback_data='unlock_bot' if bot_locked else 'lock_bot'))
    m.row(ib('🔙 Back', callback_data='back_to_main'))
    return m

def subs_kb():
    m = types.InlineKeyboardMarkup(row_width=2)
    m.row(ib('➕ Add Sub', callback_data='add_subscription'),
          ib('➖ Remove Sub', callback_data='remove_subscription'))
    m.row(ib('🔍 Check Sub', callback_data='check_subscription'))
    m.row(ib('🔙 Back', callback_data='back_to_main'))
    return m

def channels_kb():
    m = types.InlineKeyboardMarkup(row_width=2)
    m.row(ib('➕ Add Channel', callback_data='add_channel'),
          ib('➖ Remove Channel', callback_data='remove_channel'))
    m.row(ib('📋 List Channels', callback_data='list_channels'))
    m.row(ib('🔙 Back', callback_data='back_to_main'))
    return m

# ============ Welcome ============
def send_welcome(message):
    uid = message.from_user.id; chat = message.chat.id
    if bot_locked and uid not in admin_ids:
        bot.send_message(chat, f"{pe('lock')} Bot is locked. Try later."); return
    ok, missing = check_channel_membership(uid)
    if not ok:
        send_join_required(chat, missing); return
    add_active_user(uid)
    complete_referral(uid)
    limit = get_user_file_limit(uid); cnt = get_user_file_count(uid)
    limit_str = '∞' if limit == float('inf') else str(limit)
    status = ('👑 Owner' if uid == OWNER_ID else
              '🛡️ Admin' if uid in admin_ids else
              ('⭐ Premium' if uid in user_subscriptions and user_subscriptions[uid]['expiry'] > datetime.now()
               else '🆓 Free'))
    txt = (f"{pe('sparkle')} <b>Welcome {message.from_user.first_name}!</b>\n\n"
           f"🆔 User ID: <code>{uid}</code>\n"
           f"🔰 Status: {status}\n"
           f"{pe('folder')} Files: {cnt}/{limit_str}\n"
           f"{pe('diamond')} Points: {get_user_points(uid)}\n\n"
           f"Upload <code>.py</code>, <code>.js</code> or <code>.zip</code> files to host.\n"
           f"{pe('globe')} Website: {WEBSITE}")
    bot.send_message(chat, txt, reply_markup=reply_kb(uid), parse_mode='HTML')
    bot.send_message(chat, "Choose an option below:", reply_markup=main_menu(uid))

# ============ Handlers: start / text buttons ============
@bot.message_handler(commands=['start', 'help'])
def cmd_start(message):
    uid = message.from_user.id
    text = (message.text or '').split()
    if len(text) > 1 and text[1].startswith('ref_'):
        try: referrer = int(text[1][4:])
        except: referrer = None
        if referrer and referrer != uid and uid not in user_referral_by:
            save_pending_referral(uid, referrer)
    elif len(text) > 1 and text[1].startswith('task_'):
        token = text[1][5:]
        if claim_shrink_task(uid, token):
            bot.send_message(message.chat.id, f"✅ ShrinkMe link opened. +{SHRINKME_TASK_POINTS} points added! Total: {get_user_points(uid)}")
        else:
            bot.send_message(message.chat.id, "This task link is invalid, already used, or belongs to another user.")
    send_welcome(message)

@bot.message_handler(commands=['setemoji'])
def cmd_set_premium_emoji(message):
    if message.from_user.id != OWNER_ID:
        bot.reply_to(message, 'Owner only.')
        return
    total = len({emoji_id for ids in CUSTOM_EMOJI_IDS.values() for emoji_id in ids})
    bot.reply_to(
        message,
        f'✅ Premium emoji pack is loaded ({total} emoji IDs, including presentation variants).\n'
        'Matching emoji in bot messages are converted to Telegram custom emoji automatically.\n'
        'Keyboard labels may still show normal emoji because Telegram does not support custom-emoji text entities inside button labels.'
    )


@bot.message_handler(commands=['earn'])
def cmd_earn(message):
    try:
        url = create_shrink_task(message.from_user.id)
        mk = types.InlineKeyboardMarkup()
        mk.add(ib('🔗 Open ShrinkMe task', url=url))
        bot.reply_to(message, f"Open the ShrinkMe link and let it redirect back to this bot. Each unique redirect awards {SHRINKME_TASK_POINTS} points. You can generate another task afterward.", reply_markup=mk)
    except Exception as e:
        bot.reply_to(message, f"ShrinkMe is not configured: {e}")

@bot.message_handler(commands=['ping'])
def cmd_ping(message):
    t = time.time(); msg = bot.reply_to(message, "Pong!")
    bot.edit_message_text(f"Pong! {round((time.time()-t)*1000,2)} ms",
                          message.chat.id, msg.message_id)

@bot.message_handler(func=lambda m: m.text == '🌐 Website')
def txt_website(m):
    bot.reply_to(m, f"{pe('globe')} <a href='https://{WEBSITE}'>{WEBSITE}</a>",
                 parse_mode='HTML', disable_web_page_preview=False)

@bot.message_handler(func=lambda m: m.text == '📦 Install Package')
def txt_install_package(m):
    uid = m.from_user.id
    ok, missing = check_channel_membership(uid)
    if not ok:
        send_join_required(m.chat.id, missing)
        return
    if bot_locked and uid not in admin_ids:
        bot.reply_to(m, f"{pe('lock')} Locked.")
        return
    prompt = bot.send_message(
        m.chat.id,
        "📦 <b>Install Python Package</b>\n\n"
        "Send package name(s), separated by spaces or commas, OR upload a <code>requirements.txt</code> document.\n"
        "Examples: <code>requests</code> or <code>flask numpy==2.1.0</code>\n\n"
        "Packages are installed into this VPS Python environment, shared by hosted users.",
        parse_mode='HTML'
    )
    bot.register_next_step_handler(prompt, process_manual_packages)

def process_manual_packages(message):
    raw = (message.text or '').strip()
    if not raw or raw.startswith('/'):
        bot.reply_to(message, "Installation cancelled. Tap 📦 Install Package to try again.")
        return
    packages = [x for x in re.split(r'[\s,]+', raw) if x]
    if len(packages) > 10:
        bot.reply_to(message, "Maximum 10 packages per request.")
        return
    # Accept ordinary PyPI package names and version specifiers; reject pip options/URLs.
    pattern = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]*(?:\[[A-Za-z0-9_,.-]+\])?(?:(?:==|>=|<=|~=|!=|>|<)[A-Za-z0-9.*+!_-]+)?$')
    invalid = [pkg for pkg in packages if not pattern.fullmatch(pkg)]
    if invalid:
        bot.reply_to(message, "Invalid package input: <code>" + html.escape(', '.join(invalid)) + "</code>\nSend PyPI package names only; pip options and URLs are not accepted.", parse_mode='HTML')
        return
    status = bot.reply_to(message, "⏳ Installing: <code>" + html.escape(', '.join(packages)) + "</code>...", parse_mode='HTML')
    def _install():
        try:
            cmd = [sys.executable, '-m', 'pip', 'install'] + packages
            result = subprocess.run(cmd, capture_output=True, text=True,
                                    encoding='utf-8', errors='replace', timeout=600)
            if result.returncode == 0:
                out = (result.stdout or 'Installation completed successfully.')[-2500:]
                reply = "✅ <b>Package installation completed</b>\n<code>" + html.escape(', '.join(packages)) + "</code>\n\n<pre>" + html.escape(out) + "</pre>"
            else:
                out = (result.stderr or result.stdout or 'pip returned an error.')[-2500:]
                reply = "❌ <b>Package installation failed</b>\n<pre>" + html.escape(out) + "</pre>"
            bot.edit_message_text(reply, message.chat.id, status.message_id, parse_mode='HTML')
        except subprocess.TimeoutExpired:
            bot.edit_message_text("❌ Installation timed out after 10 minutes.", message.chat.id, status.message_id)
        except Exception as exc:
            bot.edit_message_text("❌ Install error: <code>" + html.escape(str(exc)) + "</code>", message.chat.id, status.message_id, parse_mode='HTML')
    threading.Thread(target=_install, daemon=True).start()


@bot.message_handler(func=lambda m: m.text == '📤 Upload File')
def txt_upload(m):
    ok, missing = check_channel_membership(m.from_user.id)
    if not ok: send_join_required(m.chat.id, missing); return
    if bot_locked and m.from_user.id not in admin_ids:
        bot.reply_to(m, f"{pe('lock')} Locked."); return
    lim = get_user_file_limit(m.from_user.id); cnt = get_user_file_count(m.from_user.id)
    if cnt >= lim:
        lim_str = '∞' if lim == float('inf') else str(lim)
        bot.reply_to(m, f"{pe('warn')} Limit reached ({cnt}/{lim_str}). Delete files first.")
        return
    bot.reply_to(m, f"{pe('upload')} Send <code>.py</code>, <code>.js</code> or <code>.zip</code> file.",
                 parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text == '📂 Check Files')
def txt_check_files(m): show_files(m.chat.id, m.from_user.id)

@bot.message_handler(func=lambda m: m.text == '⚡ Bot Speed')
def txt_speed(m): do_speed(m.chat.id, m.from_user.id)

@bot.message_handler(func=lambda m: m.text == '📊 Statistics')
def txt_stats(m): do_stats(m.chat.id, m.from_user.id)

@bot.message_handler(func=lambda m: m.text == '🎁 Refer & Earn')
def txt_refer(m): do_refer(m.chat.id, m.from_user.id)

@bot.message_handler(func=lambda m: m.text == '💎 My Points')
def txt_points(m):
    bot.reply_to(m, f"{pe('diamond')} <b>Your Points:</b> {get_user_points(m.from_user.id)}\n"
                    f"🎁 Earn {SHRINKME_TASK_POINTS} points each time you open a new ShrinkMe task link.\n"
                    f"{pe('key')} Use <code>/myref</code> to get your referral link.",
                 parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text == '📞 Contact Owner')
def txt_contact(m):
    bot.reply_to(m, f"{pe('phone')} Contact: <a href='https://t.me/{YOUR_USERNAME.replace('@','')}'>{YOUR_USERNAME}</a>",
                 parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text == '💳 Subscriptions')
def txt_subs(m):
    if m.from_user.id not in admin_ids: return
    bot.reply_to(m, f"{pe('card')} <b>Subscriptions</b>", parse_mode='HTML', reply_markup=subs_kb())

@bot.message_handler(func=lambda m: m.text == '📢 Broadcast')
def txt_broadcast(m):
    if m.from_user.id not in admin_ids: return
    ask_broadcast(m.chat.id)

@bot.message_handler(func=lambda m: m.text == '🔒 Lock Bot')
def txt_lock(m):
    global bot_locked
    if m.from_user.id not in admin_ids: return
    bot_locked = True
    bot.reply_to(m, f"{pe('lock')} Bot locked.")

@bot.message_handler(func=lambda m: m.text == '🔓 Unlock Bot')
def txt_unlock(m):
    global bot_locked
    if m.from_user.id not in admin_ids: return
    bot_locked = False
    bot.reply_to(m, f"{pe('unlock')} Bot unlocked for everyone.")

@bot.message_handler(func=lambda m: m.text == '🟢 Running All Code')
def txt_run_all(m):
    if m.from_user.id not in admin_ids: return
    run_all_scripts(m.chat.id)

@bot.message_handler(func=lambda m: m.text == '📢 Manage Channels')
def txt_channels(m):
    if m.from_user.id not in admin_ids: return
    bot.reply_to(m, f"{pe('megaphone')} <b>Channel Manager</b>", parse_mode='HTML', reply_markup=channels_kb())

@bot.message_handler(func=lambda m: m.text == '👑 Admin Panel')
def txt_admin_panel(m):
    if m.from_user.id not in admin_ids: return
    bot.reply_to(m, f"{pe('crown')} <b>Admin Panel</b>", parse_mode='HTML', reply_markup=admin_panel_kb())

@bot.message_handler(commands=['myref'])
def cmd_myref(m):
    link = referral_link(m.from_user.id)
    bot.reply_to(m, f"{pe('gift')} <b>Your Referral Link:</b>\n<code>{link}</code>\n\n"
                    f"Earn {REFERRAL_POINTS_PER_FILE} points for each new user who joins all required channels and verifies.\n"
                    f"Points: {get_user_points(m.from_user.id)}",
                 parse_mode='HTML')

# ============ Speeds / Stats / Files / Refer / Run-all ============
def do_speed(chat, uid):
    t = time.time(); bot.send_chat_action(chat, 'typing')
    ms = round((time.time()-t)*1000, 2)
    status = '🔓 Unlocked' if not bot_locked else '🔒 Locked'
    lvl = ('👑 Owner' if uid == OWNER_ID else '🛡️ Admin' if uid in admin_ids else
           ('⭐ Premium' if uid in user_subscriptions and user_subscriptions[uid]['expiry']>datetime.now() else '🆓 Free'))
    bot.send_message(chat,
        f"{pe('bolt')} <b>Bot Status</b>\nResponse: {ms} ms\nStatus: {status}\nLevel: {lvl}",
        parse_mode='HTML')

def do_stats(chat, uid):
    total_users = len(active_users)
    total_files = sum(len(f) for f in user_files.values())
    running = 0
    for k in list(bot_scripts.keys()):
        if '_' not in k: continue
        owner_str, fn = k.split('_', 1)
        try: owner_int = int(owner_str)
        except: continue
        if is_bot_running(owner_int, fn): running += 1
    txt = (f"{pe('chart')} <b>Statistics</b>\n\n"
           f"👥 Users: {total_users}\n"
           f"{pe('folder')} Files: {total_files}\n"
           f"{pe('play')} Running Scripts: {running}\n")
    if uid in admin_ids:
        txt += f"Status: {'🔴 Locked' if bot_locked else '🟢 Unlocked'}\n"
        txt += f"{pe('megaphone')} Channels: {len(required_channels)}\n"
    txt += f"{pe('diamond')} Your points: {get_user_points(uid)}"
    bot.send_message(chat, txt, parse_mode='HTML')

def show_files(chat, uid):
    files = user_files.get(uid, [])
    if not files:
        bot.send_message(chat, f"{pe('folder')} <b>Your Files</b>\n\n(No files uploaded yet.)",
                         parse_mode='HTML', reply_markup=main_menu(uid)); return
    mk = types.InlineKeyboardMarkup(row_width=1)
    for fn, ft in sorted(files):
        running = is_bot_running(uid, fn)
        icon = '🟢' if running else '🔴'
        mk.add(ib(f"{icon} {fn} ({ft})",
                                          callback_data=f'file_{uid}_{fn}'))
    mk.add(ib("🔙 Back", callback_data='back_to_main'))
    bot.send_message(chat, f"{pe('folder')} <b>Your Files</b>", parse_mode='HTML', reply_markup=mk)

def do_refer(chat, uid):
    link = referral_link(uid)
    pts = get_user_points(uid); refs = user_referral_count.get(uid, 0)
    txt = (f"{pe('gift')} <b>Refer & Earn</b>\n\n"
           f"{pe('diamond')} Your Points: <b>{pts}</b>\n"
           f"👥 Referrals: <b>{refs}</b>\n\n"
           f"⭐ Earn <b>{REFERRAL_POINTS_PER_FILE} points</b> when a new user opens your link, joins all required channels and verifies.\n\n"
           f"{pe('key')} Your link:\n<code>{link}</code>")
    bot.send_message(chat, txt, parse_mode='HTML')

def run_all_scripts(admin_chat):
    started = 0
    for uid, flist in list(user_files.items()):
        folder = get_user_folder(uid)
        for fn, ft in flist:
            if is_bot_running(uid, fn): continue
            path = os.path.join(folder, fn)
            if not os.path.exists(path): continue
            msg_obj = type('M', (), {'chat': type('C', (), {'id': admin_chat})()})()
            try:
                if ft == 'py':
                    threading.Thread(target=run_script,
                        args=(path, uid, folder, fn, msg_obj)).start()
                    started += 1
                elif ft == 'js':
                    threading.Thread(target=run_js,
                        args=(path, uid, folder, fn, msg_obj)).start()
                    started += 1
                time.sleep(0.4)
            except Exception as e:
                logger.error(f"run_all {uid}/{fn}: {e}")
    bot.send_message(admin_chat, f"{pe('check')} Started {started} scripts.")

# ============ Broadcast (FIXED) ============
def ask_broadcast(chat):
    msg = bot.send_message(chat, f"{pe('megaphone')} Send the broadcast message or /cancel.")
    bot.register_next_step_handler(msg, process_broadcast)

def process_broadcast(message):
    if message.from_user.id not in admin_ids:
        return
    if (message.text or '').lower() == '/cancel':
        bot.reply_to(message, "Cancelled.")
        return

    sent = failed = 0
    failed_ids = []

    for uid in list(active_users):
        try:
            bot.copy_message(
                chat_id=uid,
                from_chat_id=message.chat.id,
                message_id=message.message_id,
            )
            sent += 1
        except Exception as e:
            logger.error(f"Broadcast failed for {uid}: {e}")
            failed += 1
            failed_ids.append(uid)
        if sent and sent % 20 == 0:
            time.sleep(1)

    txt = f"{pe('check')} <b>Broadcast done.</b>\nSent: {sent} | Failed: {failed}"
    if failed_ids:
        txt += "\n\n❌ Failed IDs (first 10):\n" + "\n".join(
            f"<code>{i}</code>" for i in failed_ids[:10])
    bot.send_message(message.chat.id, txt, parse_mode='HTML')

# ============ requirements.txt package installer ============
def install_requirements_document(message, data):
    """Install a user's requirements.txt into the VPS Python environment."""
    if len(data) > 100 * 1024:
        bot.reply_to(message, "❌ requirements.txt is too large (maximum 100 KB).")
        return
    try:
        content = data.decode('utf-8-sig')
    except UnicodeDecodeError:
        bot.reply_to(message, "❌ requirements.txt must be a UTF-8 text file.")
        return

    requirements = []
    try:
        from pip._vendor.packaging.requirements import Requirement
        for raw_line in content.splitlines():
            line = raw_line.strip()
            if not line or line.startswith('#'):
                continue
            # Only PyPI package requirements are accepted; no pip flags,
            # local paths, VCS URLs, or direct URLs from uploaded files.
            if line.startswith('-') or line.startswith(('.', '/', '~')) or '://' in line:
                raise ValueError(f"Unsupported requirement line: {line}")
            req = Requirement(line)
            if req.url:
                raise ValueError(f"Direct URLs are not allowed: {line}")
            requirements.append(line)
    except Exception as exc:
        bot.reply_to(message, "❌ Invalid requirements.txt: <code>" + html.escape(str(exc)) + "</code>", parse_mode='HTML')
        return

    if not requirements:
        bot.reply_to(message, "❌ requirements.txt is empty.")
        return
    if len(requirements) > 100:
        bot.reply_to(message, "❌ Maximum 100 package entries per requirements.txt.")
        return

    status = bot.reply_to(
        message,
        "⏳ Installing <b>" + str(len(requirements)) + "</b> packages from <code>requirements.txt</code>...",
        parse_mode='HTML'
    )

    def _install_file():
        temp_path = None
        try:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='-requirements.txt', delete=False) as tmp:
                tmp.write('\n'.join(requirements) + '\n')
                temp_path = tmp.name
            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'install', '-r', temp_path],
                capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900
            )
            if result.returncode == 0:
                output = (result.stdout or 'All requirements installed successfully.')[-2500:]
                reply = "✅ <b>requirements.txt installed successfully</b>\nPackages: " + str(len(requirements)) + "\n\n<pre>" + html.escape(output) + "</pre>"
            else:
                output = (result.stderr or result.stdout or 'pip returned an error.')[-2500:]
                reply = "❌ <b>requirements.txt installation failed</b>\n<pre>" + html.escape(output) + "</pre>"
            bot.edit_message_text(reply, message.chat.id, status.message_id, parse_mode='HTML')
        except subprocess.TimeoutExpired:
            bot.edit_message_text("❌ Installation timed out after 15 minutes.", message.chat.id, status.message_id)
        except Exception as exc:
            bot.edit_message_text("❌ Install error: <code>" + html.escape(str(exc)) + "</code>", message.chat.id, status.message_id, parse_mode='HTML')
        finally:
            if temp_path:
                try: os.remove(temp_path)
                except OSError: pass

    threading.Thread(target=_install_file, daemon=True).start()


# ============ Document upload (FIXED) ============
@bot.message_handler(content_types=['document'])
def handle_doc(message):
    uid = message.from_user.id
    ok, missing = check_channel_membership(uid)
    if not ok: send_join_required(message.chat.id, missing); return
    if bot_locked and uid not in admin_ids:
        bot.reply_to(message, f"{pe('lock')} Locked."); return

    doc = message.document
    name = doc.file_name or ''
    if os.path.basename(name).lower() == 'requirements.txt':
        if doc.file_size > 100 * 1024:
            bot.reply_to(message, "❌ requirements.txt is too large (maximum 100 KB).")
            return
        try:
            file_info = bot.get_file(doc.file_id)
            file_data = bot.download_file(file_info.file_path)
        except Exception as exc:
            bot.reply_to(message, "❌ Could not download requirements.txt: " + html.escape(str(exc)))
            return
        install_requirements_document(message, file_data)
        return

    lim = get_user_file_limit(uid); cnt = get_user_file_count(uid)
    if cnt >= lim:
        lim_str = '∞' if lim == float('inf') else str(lim)
        bot.reply_to(message, f"{pe('warn')} Limit ({cnt}/{lim_str}). Delete files first.")
        return

    ext = os.path.splitext(name)[1].lower()
    if ext not in ('.py', '.js', '.zip'):
        bot.reply_to(message, f"{pe('cross')} Only .py, .js or .zip allowed."); return
    if doc.file_size > 20 * 1024 * 1024:
        bot.reply_to(message, f"{pe('cross')} File > 20 MB."); return

    wait = bot.reply_to(message, f"{pe('hourglass')} Downloading <code>{name}</code>...",
                        parse_mode='HTML')

    # ---- download with its own try/except so bad file_id doesn't kill poller ----
    try:
        f = bot.get_file(doc.file_id)
        data = bot.download_file(f.file_path)
    except Exception as e:
        logger.error(f"Download failed for {name}: {e}")
        try:
            bot.edit_message_text(
                f"{pe('cross')} Download failed (file may have expired): {e}",
                message.chat.id, wait.message_id)
        except: pass
        return

    try:
        folder = get_user_folder(uid)
        if ext == '.zip':
            tempdir = tempfile.mkdtemp(prefix=f'z_{uid}_')
            try:
                zp = os.path.join(tempdir, name)
                with open(zp, 'wb') as x: x.write(data)
                with zipfile.ZipFile(zp) as z: z.extractall(tempdir)
                if os.path.exists(os.path.join(tempdir, 'requirements.txt')):
                    subprocess.run([sys.executable,'-m','pip','install','-r',
                                    os.path.join(tempdir,'requirements.txt')],
                                   capture_output=True, text=True, encoding='utf-8', errors='ignore')
                if os.path.exists(os.path.join(tempdir, 'package.json')):
                    subprocess.run(['npm','install'], cwd=tempdir,
                                   capture_output=True, text=True, encoding='utf-8', errors='ignore')
                py = [x for x in os.listdir(tempdir) if x.endswith('.py')]
                js = [x for x in os.listdir(tempdir) if x.endswith('.js')]
                main = None; ftype = None
                for pref in ('main.py','bot.py','app.py'):
                    if pref in py: main, ftype = pref, 'py'; break
                if not main:
                    for pref in ('index.js','main.js','bot.js','app.js'):
                        if pref in js: main, ftype = pref, 'js'; break
                if not main and py: main, ftype = py[0], 'py'
                if not main and js: main, ftype = js[0], 'js'
                if not main:
                    bot.edit_message_text(f"{pe('cross')} No .py/.js in archive.",
                                          message.chat.id, wait.message_id, parse_mode='HTML'); return
                for item in os.listdir(tempdir):
                    src = os.path.join(tempdir, item); dst = os.path.join(folder, item)
                    if os.path.isdir(dst): shutil.rmtree(dst)
                    elif os.path.exists(dst): os.remove(dst)
                    shutil.move(src, dst)
                save_user_file(uid, main, ftype)
                bot.edit_message_text(f"{pe('check')} Extracted. Starting <code>{main}</code>...",
                                      message.chat.id, wait.message_id, parse_mode='HTML')
                path = os.path.join(folder, main)
                (run_script if ftype == 'py' else run_js)(path, uid, folder, main, message)
            finally:
                shutil.rmtree(tempdir, ignore_errors=True)
        else:
            path = os.path.join(folder, name)
            with open(path, 'wb') as x: x.write(data)
            save_user_file(uid, name, 'py' if ext == '.py' else 'js')
            bot.edit_message_text(f"{pe('check')} Downloaded. Starting <code>{name}</code>...",
                                  message.chat.id, wait.message_id, parse_mode='HTML')
            (run_script if ext == '.py' else run_js)(path, uid, folder, name, message)
    except Exception as e:
        logger.error(f"Upload error: {e}", exc_info=True)
        try: bot.edit_message_text(f"{pe('cross')} Error: {e}",
                                    message.chat.id, wait.message_id)
        except: pass

# Telegram sends this update when a user requests to join via an approval link.
@bot.chat_join_request_handler()
def record_channel_join_request(join_request):
    try:
        cid = str(join_request.chat.id)
        uid = join_request.from_user.id
        if cid not in required_channels:
            return
        with DBLOCK:
            db = _db(); cur = db.cursor()
            cur.execute('INSERT OR IGNORE INTO channel_join_requests(channel_id,user_id) VALUES(?,?)', (cid, uid))
            db.commit(); db.close()
        try:
            bot.send_message(uid, f"✅ Join request received for {required_channels[cid].get('title', 'the channel')}. It counts as joined for verification.")
        except Exception:
            pass
    except Exception as e:
        logger.warning(f"Join request handler failed: {e}")

# ============ Admin: browse and download every user's hosted files ============
def admin_hosted_users_page(chat_id, page=0):
    if page < 0: page = 0
    try:
        user_ids = sorted(int(x) for x in os.listdir(UPLOAD_BOTS_DIR)
                          if x.isdigit() and os.path.isdir(os.path.join(UPLOAD_BOTS_DIR, x)))
    except Exception:
        user_ids = []
    per_page = 20
    total_pages = max(1, (len(user_ids) + per_page - 1) // per_page)
    page = min(page, total_pages - 1)
    mk = types.InlineKeyboardMarkup(row_width=1)
    for owner in user_ids[page * per_page:(page + 1) * per_page]:
        folder = os.path.join(UPLOAD_BOTS_DIR, str(owner))
        try:
            count = sum(1 for name in os.listdir(folder)
                        if os.path.isfile(os.path.join(folder, name)) and not name.endswith('.log'))
        except Exception:
            count = 0
        mk.add(ib(f"👤 {owner} — {count} files",
                                          callback_data=f'af_user_{owner}_0'))
    nav = []
    if page > 0:
        nav.append(ib('⬅️ Previous', callback_data=f'af_users_{page-1}'))
    if page + 1 < total_pages:
        nav.append(ib('Next ➡️', callback_data=f'af_users_{page+1}'))
    if nav: mk.row(*nav)
    mk.add(ib('🔙 Admin Panel', callback_data='admin_panel'))
    bot.send_message(chat_id,
        f"🗂️ <b>All Hosted Files</b>\nUsers: {len(user_ids)}\nPage {page+1}/{total_pages}\n\nSelect a user:",
        reply_markup=mk, parse_mode='HTML')

def admin_hosted_user_files(chat_id, owner, page=0):
    if not os.path.isdir(os.path.join(UPLOAD_BOTS_DIR, str(owner))):
        bot.send_message(chat_id, 'User folder not found.'); return
    folder = os.path.realpath(os.path.join(UPLOAD_BOTS_DIR, str(owner)))
    try:
        names = sorted(name for name in os.listdir(folder)
                       if os.path.isfile(os.path.join(folder, name)) and not name.endswith('.log'))
    except Exception as e:
        bot.send_message(chat_id, f"Could not list files: {html.escape(str(e))}", parse_mode='HTML'); return
    per_page = 15
    total_pages = max(1, (len(names) + per_page - 1) // per_page)
    page = max(0, min(page, total_pages - 1))
    mk = types.InlineKeyboardMarkup(row_width=1)
    for name in names[page * per_page:(page + 1) * per_page]:
        safe_name = name if len(name) <= 48 else name[:45] + '...'
        mk.add(ib(f"📄 {safe_name}", callback_data=f'af_get_{owner}_{name}'))
    nav = []
    if page > 0: nav.append(ib('⬅️ Previous', callback_data=f'af_user_{owner}_{page-1}'))
    if page + 1 < total_pages: nav.append(ib('Next ➡️', callback_data=f'af_user_{owner}_{page+1}'))
    if nav: mk.row(*nav)
    mk.add(ib('⬅️ All Users', callback_data='af_users_0'))
    bot.send_message(chat_id,
        f"📂 <b>Hosted files for user</b> <code>{owner}</code>\nFiles: {len(names)} | Page {page+1}/{total_pages}\n\nTap a file to download:",
        reply_markup=mk, parse_mode='HTML')

# ============ Callback router ============
@bot.callback_query_handler(func=lambda c: True)
def cb_router(call):
    global bot_locked
    try:
        d = call.data; uid = call.from_user.id
        if d == 'verify_join':
            ok, missing = check_channel_membership(uid)
            if ok:
                bot.answer_callback_query(call.id, "✅ Verified!", show_alert=True)
                send_welcome(call.message)
            else:
                bot.answer_callback_query(call.id, "❌ Still missing channels.", show_alert=True)
                send_join_required(call.message.chat.id, missing)
            return
        if d.startswith('noinvite_'):
            bot.answer_callback_query(call.id, "Private channel — contact admin for invite.", show_alert=True); return

        ok, missing = check_channel_membership(uid)
        if not ok and uid not in admin_ids:
            send_join_required(call.message.chat.id, missing)
            bot.answer_callback_query(call.id, "Join channels first.", show_alert=True); return

        if d.startswith('af_'):
            if uid not in admin_ids:
                bot.answer_callback_query(call.id, 'Admin only.', show_alert=True); return
            bot.answer_callback_query(call.id)
            if d.startswith('af_users_'):
                page = int(d.rsplit('_', 1)[1])
                admin_hosted_users_page(call.message.chat.id, page)
            elif d.startswith('af_user_'):
                _, _, owner_str, page_str = d.split('_', 3)
                admin_hosted_user_files(call.message.chat.id, int(owner_str), int(page_str))
            elif d.startswith('af_get_'):
                _, _, owner_str, fn = d.split('_', 3)
                owner = int(owner_str)
                folder = os.path.realpath(os.path.join(UPLOAD_BOTS_DIR, str(owner)))
                path = os.path.realpath(os.path.join(folder, fn))
                if os.path.commonpath([folder, path]) != folder or not os.path.isfile(path):
                    bot.send_message(call.message.chat.id, 'File not found or invalid path.'); return
                size = os.path.getsize(path)
                try:
                    with open(path, 'rb') as stream:
                        bot.send_document(call.message.chat.id, stream,
                            caption=f"📄 <b>{html.escape(os.path.basename(path))}</b>\nOwner ID: <code>{owner}</code>\nSize: {size:,} bytes",
                            parse_mode='HTML', timeout=120)
                except Exception as e:
                    bot.send_message(call.message.chat.id,
                        f"Download failed: <code>{html.escape(str(e))}</code>", parse_mode='HTML')
            return
        if d == 'upload':
            bot.answer_callback_query(call.id)
            bot.send_message(call.message.chat.id, f"{pe('upload')} Send .py, .js or .zip.", parse_mode='HTML')
        elif d == 'check_files':
            bot.answer_callback_query(call.id); show_files(call.message.chat.id, uid)
        elif d == 'speed':
            bot.answer_callback_query(call.id); do_speed(call.message.chat.id, uid)
        elif d == 'stats':
            bot.answer_callback_query(call.id); do_stats(call.message.chat.id, uid)
        elif d == 'refer':
            bot.answer_callback_query(call.id); do_refer(call.message.chat.id, uid)
        elif d == 'earn_shrink':
            bot.answer_callback_query(call.id)
            try:
                url = create_shrink_task(uid)
                mk = types.InlineKeyboardMarkup()
                mk.add(ib('🔗 Open ShrinkMe task', url=url))
                bot.send_message(call.message.chat.id, f'Open the ShrinkMe link and let it redirect back to this bot. Each unique redirect earns {SHRINKME_TASK_POINTS} points. You may generate another task afterward.', reply_markup=mk)
            except Exception as e:
                bot.send_message(call.message.chat.id, f'ShrinkMe is not configured: {e}')
        elif d == 'my_points':
            bot.answer_callback_query(call.id); txt_points(call.message)
        elif d == 'back_to_main':
            bot.answer_callback_query(call.id)
            try:
                bot.edit_message_text("Main menu:", call.message.chat.id, call.message.message_id,
                                      reply_markup=main_menu(uid))
            except: pass
        elif d.startswith('file_'):
            _, owner_str, fn = d.split('_', 2); owner = int(owner_str)
            if not (uid == owner or uid in admin_ids):
                bot.answer_callback_query(call.id, "Not yours.", show_alert=True); return
            bot.answer_callback_query(call.id)
            running = is_bot_running(owner, fn)
            ft = next((f[1] for f in user_files.get(owner, []) if f[0]==fn), '?')
            bot.edit_message_text(
                f"⚙️ <b>{fn}</b> ({ft}) — Owner <code>{owner}</code>\n"
                f"Status: {'🟢 Running' if running else '🔴 Stopped'}",
                call.message.chat.id, call.message.message_id,
                reply_markup=control_kb(owner, fn, running), parse_mode='HTML')
        elif d.startswith('start_'):
            _, owner_str, fn = d.split('_', 2); owner = int(owner_str)
            if not (uid == owner or uid in admin_ids):
                bot.answer_callback_query(call.id, "Denied.", show_alert=True); return
            if is_bot_running(owner, fn):
                bot.answer_callback_query(call.id, "Already running.", show_alert=True); return
            folder = get_user_folder(owner); path = os.path.join(folder, fn)
            if not os.path.exists(path):
                bot.answer_callback_query(call.id, "File missing.", show_alert=True); return
            ft = next((f[1] for f in user_files.get(owner, []) if f[0]==fn), 'py')
            bot.answer_callback_query(call.id, "Starting...")
            (run_script if ft=='py' else run_js)(path, owner, folder, fn, call.message)
        elif d.startswith('stop_'):
            _, owner_str, fn = d.split('_', 2); owner = int(owner_str)
            if not (uid == owner or uid in admin_ids):
                bot.answer_callback_query(call.id, "Denied.", show_alert=True); return
            key = f"{owner}_{fn}"
            if key in bot_scripts: kill_tree(bot_scripts[key]); bot_scripts.pop(key, None)
            bot.answer_callback_query(call.id, "Stopped.")
            running = is_bot_running(owner, fn)
            try:
                bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id,
                                               reply_markup=control_kb(owner, fn, running))
            except: pass
        elif d.startswith('restart_'):
            _, owner_str, fn = d.split('_', 2); owner = int(owner_str)
            if not (uid == owner or uid in admin_ids):
                bot.answer_callback_query(call.id, "Denied.", show_alert=True); return
            key = f"{owner}_{fn}"
            if key in bot_scripts: kill_tree(bot_scripts[key]); bot_scripts.pop(key, None)
            time.sleep(1)
            folder = get_user_folder(owner); path = os.path.join(folder, fn)
            ft = next((f[1] for f in user_files.get(owner, []) if f[0]==fn), 'py')
            bot.answer_callback_query(call.id, "Restarting...")
            (run_script if ft=='py' else run_js)(path, owner, folder, fn, call.message)
        elif d.startswith('delete_'):
            _, owner_str, fn = d.split('_', 2); owner = int(owner_str)
            if not (uid == owner or uid in admin_ids):
                bot.answer_callback_query(call.id, "Denied.", show_alert=True); return
            key = f"{owner}_{fn}"
            if key in bot_scripts: kill_tree(bot_scripts[key]); bot_scripts.pop(key, None)
            folder = get_user_folder(owner)
            for f in (fn, f"{os.path.splitext(fn)[0]}.log"):
                p = os.path.join(folder, f)
                if os.path.exists(p): os.remove(p)
            remove_user_file_db(owner, fn)
            bot.answer_callback_query(call.id, "Deleted.")
            show_files(call.message.chat.id, uid)
        elif d.startswith('logs_'):
            _, owner_str, fn = d.split('_', 2)
            owner = int(owner_str)
            if not (uid == owner or uid in admin_ids):
                bot.answer_callback_query(call.id, "Denied.", show_alert=True)
                return

            folder = get_user_folder(owner)
            lp = os.path.join(folder, f"{os.path.splitext(fn)[0]}.log")
            if not os.path.isfile(lp):
                running = is_bot_running(owner, fn)
                bot.answer_callback_query(call.id)
                status = ("The script is running, but its log file has not been created yet."
                          if running else "No log file exists yet. Start the file first.")
                bot.send_message(call.message.chat.id,
                                 f"📜 <b>Logs — {html.escape(fn)}</b>\\n{status}",
                                 parse_mode='HTML')
                return

            try:
                with open(lp, 'r', encoding='utf-8', errors='replace') as f:
                    f.seek(0, os.SEEK_END)
                    size = f.tell()
                    f.seek(max(0, size - 2500), os.SEEK_SET)
                    data = f.read()
            except Exception as e:
                bot.answer_callback_query(call.id, "Could not read log.", show_alert=True)
                bot.send_message(call.message.chat.id,
                                 f"Log read error: <code>{html.escape(str(e))}</code>",
                                 parse_mode='HTML')
                return

            bot.answer_callback_query(call.id)
            safe_data = html.escape(data.strip() or "(Log is empty. The script may not have printed anything yet.)")
            bot.send_message(
                call.message.chat.id,
                f"📜 <b>Logs — {html.escape(fn)}</b>\\n<pre>{safe_data}</pre>",
                parse_mode='HTML'
            )
        # --- admin callbacks ---
        elif d in ('subscription','broadcast','lock_bot','unlock_bot','run_all_scripts',
                   'manage_channels','admin_panel','add_admin','remove_admin','list_admins',
                   'add_channel','remove_channel','list_channels','add_subscription',
                   'remove_subscription','check_subscription'):
            if uid not in admin_ids:
                bot.answer_callback_query(call.id, "Admin only.", show_alert=True); return
            if d == 'subscription':
                bot.answer_callback_query(call.id)
                bot.send_message(call.message.chat.id, f"{pe('card')} Subscriptions",
                                 reply_markup=subs_kb(), parse_mode='HTML')
            elif d == 'broadcast':
                bot.answer_callback_query(call.id); ask_broadcast(call.message.chat.id)
            elif d == 'lock_bot':
                bot_locked = True; bot.answer_callback_query(call.id, "Locked")
            elif d == 'unlock_bot':
                bot_locked = False; bot.answer_callback_query(call.id, "Unlocked")
            elif d == 'run_all_scripts':
                bot.answer_callback_query(call.id, "Starting..."); run_all_scripts(call.message.chat.id)
            elif d == 'manage_channels':
                bot.answer_callback_query(call.id)
                bot.send_message(call.message.chat.id, f"{pe('megaphone')} Channels",
                                 reply_markup=channels_kb(), parse_mode='HTML')
            elif d == 'admin_panel':
                bot.answer_callback_query(call.id)
                bot.send_message(call.message.chat.id, f"{pe('crown')} Admin Panel",
                                 reply_markup=admin_panel_kb(), parse_mode='HTML')
            elif d == 'add_admin':
                bot.answer_callback_query(call.id)
                if uid != OWNER_ID: bot.send_message(call.message.chat.id, "Owner only."); return
                m = bot.send_message(call.message.chat.id, "Enter user ID to promote:")
                bot.register_next_step_handler(m, step_add_admin)
            elif d == 'remove_admin':
                bot.answer_callback_query(call.id)
                if uid != OWNER_ID: bot.send_message(call.message.chat.id, "Owner only."); return
                m = bot.send_message(call.message.chat.id, "Enter user ID to demote:")
                bot.register_next_step_handler(m, step_remove_admin)
            elif d == 'list_admins':
                bot.answer_callback_query(call.id)
                txt = "\n".join(f"- <code>{a}</code>{' (Owner)' if a==OWNER_ID else ''}" for a in sorted(admin_ids))
                bot.send_message(call.message.chat.id, f"👑 Admins:\n{txt}", parse_mode='HTML')
            elif d == 'add_channel':
                bot.answer_callback_query(call.id)
                m = bot.send_message(call.message.chat.id,
                    "<b>Add Channel</b>\nSend: <code>Channel ID or @username | Title | Invite Link</code>\n\n"
                    "Example: <code>-1001234567890 | My Channel | https://t.me/+invitecode</code>\n"
                    "For a public channel, invite link can be https://t.me/username.\n"
                    "Bot must be admin. For approval-required links, enable join requests and give the bot permission to manage invite links/join requests.", parse_mode='HTML')
                bot.register_next_step_handler(m, step_add_channel)
            elif d == 'remove_channel':
                bot.answer_callback_query(call.id)
                m = bot.send_message(call.message.chat.id, "Enter channel ID or @username to remove:")
                bot.register_next_step_handler(m, step_remove_channel)
            elif d == 'list_channels':
                bot.answer_callback_query(call.id)
                if not required_channels:
                    bot.send_message(call.message.chat.id, "No channels added."); return
                txt = "\n".join(f"• <code>{cid}</code> — {info.get('title','?')}\n  {info.get('invite_link') or info.get('username') or 'No link'}"
                                for cid, info in required_channels.items())
                bot.send_message(call.message.chat.id, f"{pe('megaphone')} Channels:\n{txt}",
                                 parse_mode='HTML')
            elif d == 'add_subscription':
                bot.answer_callback_query(call.id)
                m = bot.send_message(call.message.chat.id, "Format: <code>user_id days</code>", parse_mode='HTML')
                bot.register_next_step_handler(m, step_add_sub)
            elif d == 'remove_subscription':
                bot.answer_callback_query(call.id)
                m = bot.send_message(call.message.chat.id, "Enter user ID to remove sub:")
                bot.register_next_step_handler(m, step_remove_sub)
            elif d == 'check_subscription':
                bot.answer_callback_query(call.id)
                m = bot.send_message(call.message.chat.id, "Enter user ID to check:")
                bot.register_next_step_handler(m, step_check_sub)
    except Exception as e:
        logger.error(f"Callback error {call.data}: {e}", exc_info=True)
        try: bot.answer_callback_query(call.id, "Error.", show_alert=True)
        except: pass

# --- admin next-step handlers ---
def step_add_admin(m):
    if m.from_user.id != OWNER_ID: return
    try:
        aid = int(m.text.strip())
        if aid == OWNER_ID: bot.reply_to(m, "Owner already."); return
        if aid in admin_ids: bot.reply_to(m, "Already admin."); return
        add_admin_db(aid); bot.reply_to(m, f"{pe('check')} Admin <code>{aid}</code> added.", parse_mode='HTML')
        try: bot.send_message(aid, "🎉 You are now an admin!")
        except: pass
    except: bot.reply_to(m, "Invalid ID.")

def step_remove_admin(m):
    if m.from_user.id != OWNER_ID: return
    try:
        aid = int(m.text.strip())
        if remove_admin_db(aid): bot.reply_to(m, f"{pe('check')} Removed.", parse_mode='HTML')
        else: bot.reply_to(m, "Failed / not admin.")
    except: bot.reply_to(m, "Invalid ID.")

def step_add_channel(m):
    if m.from_user.id not in admin_ids: return
    try:
        parts = [p.strip() for p in m.text.split('|')]
        if len(parts) < 3:
            bot.reply_to(m, "Please send all 3 fields: <code>Channel ID | Title | Invite Link</code>", parse_mode='HTML'); return
        cid, title, invite_link = parts[0], parts[1], parts[2]
        username = cid if cid.startswith('@') else ''
        try:
            chat = bot.get_chat(cid if cid.startswith('@') else int(cid))
            if not username and getattr(chat, 'username', None): username = '@' + chat.username
            title = title or chat.title
            real_id = str(chat.id)
        except Exception as e:
            bot.reply_to(m, f"{pe('warn')} Could not resolve channel: {e}\nKeeping the supplied ID; ensure the bot is admin.")
            real_id = cid
        if not invite_link.startswith(('https://t.me/', 'http://t.me/')):
            bot.reply_to(m, "Invite link must start with https://t.me/"); return
        add_channel_db(real_id, username, title, invite_link)
        bot.reply_to(m, f"{pe('check')} Channel <code>{real_id}</code> added with its join link.", parse_mode='HTML')
    except Exception as e:
        bot.reply_to(m, f"Error: {e}")

def step_remove_channel(m):
    if m.from_user.id not in admin_ids: return
    cid = m.text.strip()
    if cid.startswith('@'):
        for k, v in list(required_channels.items()):
            if v.get('username','').lower() == cid.lower():
                remove_channel_db(k); bot.reply_to(m, f"{pe('check')} Removed {k}.", parse_mode='HTML'); return
        bot.reply_to(m, "Channel not found by username."); return
    if cid in required_channels:
        remove_channel_db(cid); bot.reply_to(m, f"{pe('check')} Removed {cid}.", parse_mode='HTML')
    else:
        bot.reply_to(m, "Channel ID not found.")

def step_add_sub(m):
    if m.from_user.id not in admin_ids: return
    try:
        uid_str, days_str = m.text.split()
        uid, days = int(uid_str), int(days_str)
        cur = user_subscriptions.get(uid, {}).get('expiry', datetime.now())
        if cur < datetime.now(): cur = datetime.now()
        new = cur + timedelta(days=days)
        save_subscription(uid, new)
        bot.reply_to(m, f"{pe('check')} Sub <code>{uid}</code> till {new:%Y-%m-%d}.",
                     parse_mode='HTML')
    except: bot.reply_to(m, "Format: <code>user_id days</code>", parse_mode='HTML')

def step_remove_sub(m):
    if m.from_user.id not in admin_ids: return
    try:
        uid = int(m.text.strip())
        remove_subscription_db(uid); bot.reply_to(m, "Removed.")
    except: bot.reply_to(m, "Invalid.")

def step_check_sub(m):
    if m.from_user.id not in admin_ids: return
    try:
        uid = int(m.text.strip())
        s = user_subscriptions.get(uid)
        if not s: bot.reply_to(m, "No sub."); return
        exp = s['expiry']
        bot.reply_to(m, f"User {uid}: expires {exp:%Y-%m-%d %H:%M}")
    except: bot.reply_to(m, "Invalid.")

# ============ Cleanup ============
def cleanup():
    for k in list(bot_scripts.keys()):
        kill_tree(bot_scripts[k]); bot_scripts.pop(k, None)

atexit.register(cleanup)

# ============ Launch ============
if __name__ == '__main__':
    logger.info(f"Starting — owner {OWNER_ID} — website {WEBSITE}")
    keep_alive()
    while True:
        try:
            bot.infinity_polling(timeout=60, long_polling_timeout=30, allowed_updates=["message", "callback_query", "chat_join_request"])
        except Exception as e:
            logger.error(f"Polling crashed: {e}; retry in 10s")
            time.sleep(10)