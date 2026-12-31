import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# PAGE CONFIGURATION
# ==============================================================================
st.set_page_config(
    page_title="Hala's Hug Collection & 2027 New Year 💗",
    page_icon="🎀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# 🛠️ PERSONALIZE THIS SECTION (NEVER USING HALA & BALWAH TOGETHER)
# ==============================================================================
GIRLFRIEND_NAME = "Hala"
GIRLFRIEND_NICKNAME = "Balwah"
YOUR_NAME = "Rahul"

QUIZ_QUESTIONS = [
    {
        "question": "1. Who loves the other person a tiny bit more? 😉",
        "options": ["Hala", "Rahul", "Both equally (trick question!)"],
        "answer": "Rahul",
    },
    {
        "question": "2. What is my favorite nickname for you?",
        "placeholder": "Type my favorite nickname for you...",
        "answer": "balwah",
    },
    {
        "question": "3. What is the one thing I can never resist doing when I see you?",
        "options": ["Hugging you forever", "Stealing your snacks", "Both!"],
        "answer": "Hugging you forever",
    },
]

REASONS_I_LOVE_YOU = [
    "The way your smile instantly makes my worst days disappear.",
    "How safe and calm I feel whenever I'm talking to you.",
    "Your cute laugh—honestly my favorite sound in the world.",
    "How strong, kind, and caring you are even when things get tough.",
    "The way you look at me like I'm the only person in the room.",
    "Because even from miles away, you still feel like home.",
    "Every little inside joke only the two of us understand.",
    f"Because you're my {GIRLFRIEND_NICKNAME}, and nobody else could ever compare.",
]

INSTANT_SMILE_NOTES = [
    f"📰 Breaking News: {GIRLFRIEND_NAME}'s smile has officially been declared the cutest thing on the planet!",
    f"📈 Fun Fact: Thinking about you instantly upgrades {YOUR_NAME}'s mood by 1000%.",
    f"🔔 Notification Check: You are literally my favorite person to see on my screen, {GIRLFRIEND_NICKNAME}.",
    "⚠️ Warning: Extreme levels of hugs, hot chocolate, and forehead kisses waiting for you next time we meet!",
    "☀️ Little Reminder: Even on your quietest days, you make my world so much brighter.",
    f"🏆 Award Unlocked: Best Girlfriend in the Universe goes to... {GIRLFRIEND_NAME}! (No competition allowed.)",
    "🍋 Secret: If lemon flavour chips and hot chocolate could travel through Wi-Fi, I'd send you a feast right now.",
]

SECRET_LOVE_LETTER = f"""
My dearest {GIRLFRIEND_NICKNAME},<br><br>
You found the hidden letter! I made this little pink corner of the internet just for you, 
so that whenever I'm not physically right next to you, you never have to doubt how loved you are.<br><br>
Every hug and every 2027 wish in here is a promise for a real one—plus shawarma, lemon chips, and hot chocolate—the very next time I hold you.<br><br>
Forever yours,<br>
<b>{YOUR_NAME} ❤️</b>
"""

# ==============================================================================
# 📖 SCENARIOS: STORIES, SURPRISES & ARCADE ADVENTURES
# ==============================================================================
SCENARIOS = {
    "missing_her_story": {
        "type": "story",
        "title": "🥺 Scenario 1: The Night I Missed You Too Much",
        "subtitle": "A little story about what happens when you're not around...",
        "has_guess": True,
        "pages": [
            (
                "🌙 <b>Chapter 1: An Ordinary Quiet Night... Almost.</b><br><br>"
                "It started as a completely normal, quiet evening. I told myself I was going to stay super focused "
                "and get all my things done without any distractions.<br><br>"
                "That plan lasted approximately <b>five minutes</b>.<br><br>"
                "I kept checking my phone for no reason, just hoping to see your name pop up. "
                "Then I caught myself smiling at nothing at all, just thinking about your voice and how effortlessly "
                "you make even the most ordinary days feel special. Suddenly, the whole room felt way too quiet without you."
            ),
            (
                "✨ <b>Chapter 2: Blame the Stars (and Your Smile).</b><br><br>"
                "So I took a quiet breather, looked up at the night sky, and realized something very simple:<br><br>"
                "<i>No matter how busy a day gets, my favorite part of every day is still you.</i><br><br>"
                f"Since I couldn't walk right up to {GIRLFRIEND_NAME} and steal a real hug at that moment, "
                "I decided to put all that missing-you energy into making a tiny secret just to see you smile."
            ),
            (
                "💌 <b>Chapter 3: The Little Twist...</b><br><br>"
                "Want to know what I put together while missing you?<br><br>"
                "Look right around you—<b>you're literally inside it right now.</b> ❤️<br><br>"
                "Every button, every animation, and every goofy line on this page is just my way of wrapping my arms around you from afar. "
                "Wait... there's one more little surprise waiting inside the envelope below!"
            ),
        ],
        "surprise_title": f"🌟 Surprise Note for {GIRLFRIEND_NAME}",
        "surprise_message": (
            f"If this made you smile even a tiny bit, my mission worked! 🥰<br><br>"
            f"<b>Official Promise:</b> Whenever we meet next, you are getting <b>one extra-long, zero-escape hug</b> "
            f"for every single minute I spent missing you while putting this together.<br><br>"
            f"— Forever thinking about you, <b>{YOUR_NAME}</b> 💗"
        ),
    },
    "little_reminder_story": {
        "type": "story",
        "title": "🌸 Scenario 2: Whenever You Need a Little Reminder",
        "subtitle": "Open this anytime you want a soft smile and a confidence boost...",
        "has_guess": False,
        "pages": [
            (
                "🌷 <b>Chapter 1: Just In Case You Forgot Today...</b><br><br>"
                "Life gets noisy sometimes. Between tiring days, random stress, and overthinking, "
                "it's easy to forget just how wonderful you really are.<br><br>"
                "So let me pause everything for ten seconds and remind you of a few facts:"
            ),
            (
                "💖 <b>Chapter 2: The Truth About You.</b><br><br>"
                "1. You have a heart that makes the people around you feel genuinely cared for.<br>"
                "2. Your smile has the magical ability to turn my whole day around in two seconds.<br>"
                f"3. No matter what kind of day you're having, you are <b>always</b> enough, and you are <b>always</b> deeply loved by {YOUR_NAME}."
            ),
        ],
        "surprise_title": f"🎀 Golden Smile Guarantee for {GIRLFRIEND_NICKNAME}",
        "surprise_message": (
            f"You officially have a <b>Lifetime Supply of {YOUR_NAME} Cheering For You!</b> 🎉<br><br>"
            f"Bad day? Tell me. Good day? Tell me first. Random thought at 2 AM? Tell me anyway. "
            f"I'm always in your corner, {GIRLFRIEND_NICKNAME}. 💕"
        ),
    },
    "argue_in_jungle": {
        "type": "arcade",
        "title": "🕹️ Scenario 3: Argue in Jungle (Arcade Game)",
        "subtitle": "Lost in the wild, arguing over directions, surviving together & falling in love! 🌴❤️",
    },
}

AUDIO_FILES = {
    "miss_you": "audio/miss_you.mp3",
    "never_ending": "audio/never_ending.mp3",
    "forehead_kiss": "audio/forehead_kiss.mp3",
    "tightest": "audio/tightest.mp3",
    "bad_day": "audio/bad_day.mp3",
    "surprise": "audio/surprise.mp3",
    "goodnight": "audio/goodnight.mp3",
    "new_year": "audio/new_year.mp3",
}


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def get_rahul_hour():
    rahul_tz = timezone(timedelta(hours=5, minutes=30))
    return datetime.now(rahul_tz).hour


def play_optional_audio(audio_id: str, show_placeholder: bool = False):
    path_str = AUDIO_FILES.get(audio_id, "")
    if path_str and Path(path_str).exists():
        st.caption(f"🎙️ Voice message from {YOUR_NAME} for {GIRLFRIEND_NICKNAME}:")
        st.audio(path_str)
    elif show_placeholder:
        st.info(
            f"🎙️ **{YOUR_NAME}'s New Year Voice Note Slot:** Save your voice recording as "
            f"`audio/new_year.mp3` (next to this script) and it will automatically appear right here for {GIRLFRIEND_NAME}!"
        )


def claim_hug(hug_id: str):
    if hug_id not in st.session_state.unlocked_hugs:
        st.session_state.unlocked_hugs.add(hug_id)
    st.session_state.total_hugs += 1


def reset_jungle_game():
    st.session_state.jungle_stage = 1
    st.session_state.jungle_love = 75
    st.session_state.jungle_hp = 100
    st.session_state.jungle_log = ""
    st.session_state.jungle_argued = False
    st.session_state.jungle_survived_tasks = set()


def reset_portal_game():
    st.session_state.portal_stage = 1
    st.session_state.portal_awake = 80
    st.session_state.portal_love = 80
    st.session_state.portal_log = ""
    st.session_state.portal_snacks = set()
    st.session_state.portal_boosts = set()
    st.session_state.portal_secret_code = False
    st.session_state.portal_ending = ""


# ==============================================================================
# SESSION STATE INITIALIZATION
# ==============================================================================
defaults = {
    "active_view": "menu",
    "selected_hug": None,
    "unlocked_hugs": set(),
    "total_hugs": 0,
    "squeeze_power": 0,
    "umbrella_called": False,
    "gift_opened": False,
    "quiz_passed": False,
    "current_reason": None,
    "easter_egg_clicks": 0,
    "claimed_vouchers": [],
    "teddy_outfit": "Rahul's Hoodie",
    "mood": None,
    "selected_scenario": None,
    "story_step": 0,
    "story_surprise_opened": False,
    "completed_stories": set(),
    "chapter_guess": None,
    "instant_smile": None,
    "bonus_smile_note": None,
    # Argue in Jungle
    "jungle_stage": 1,
    "jungle_love": 75,
    "jungle_hp": 100,
    "jungle_log": "",
    "jungle_argued": False,
    "jungle_survived_tasks": set(),
    # New Year 2027 Pink Date & Party
    "ny_preview_mode": "Live Real-Time 🕰️",
    "ny_toast_count": 0,
    "ny_date_love": 75,
    "ny_reaction_msg": f"Tap any favorite treat, clink mugs, or pick a romantic prompt below to surprise {GIRLFRIEND_NICKNAME}! 💕✨",
    "ny_last_action": "idle",  # idle, toast, chips, shawarma, kiss, hug, gift, song, whisper
    "ny_date_chapter": 0,
    "ny_hala_mood_reply": "",
    "ny_envelopes_opened": set(),
    "ny_wishes": [
        f"More late-night talks, hot chocolate & zero distance in 2027 — {YOUR_NAME} ❤️",
        f"Endless lemon chips, shawarma dates & forehead kisses for {GIRLFRIEND_NICKNAME} ✨",
    ],
    "ny_wrapped_idx": 0,
    "ny_wrapped_sparkle": "",
    # Time-Portal Rescue
    "portal_stage": 1,
    "portal_awake": 80,
    "portal_love": 80,
    "portal_log": "",
    "portal_snacks": set(),
    "portal_boosts": set(),
    "portal_secret_code": False,
    "portal_ending": "",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ==============================================================================
# CUSTOM CSS STYLING (100% PINK ROMANTIC THEME + CRISP READABILITY)
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@500;600;700;800&display=swap');

    .stApp {
        background: linear-gradient(135deg, #fff0f6 0%, #ffe0ec 48%, #ffd6e7 100%);
        color: #500724;
        font-family: 'Quicksand', sans-serif;
    }

    .block-container {
        max-width: 1140px;
        padding-top: 1.4rem;
        padding-bottom: 2.5rem;
    }

    h1, h2, h3, h4, p, span, label, div {
        font-family: 'Quicksand', sans-serif;
    }

    /* Ensure all standard text, labels, captions & markdown stay crisp dark berry */
    .stMarkdown, .stCaption, label, p, h1, h2, h3, h4 {
        color: #500724 !important;
    }

    /* Inputs & Selectboxes crisp pink-white styling */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #ffffff !important;
        border: 2px solid #f472b6 !important;
        border-radius: 14px !important;
        color: #500724 !important;
    }
    div[data-baseweb="select"] span,
    div[data-baseweb="input"] input {
        color: #500724 !important;
        font-weight: 700 !important;
    }

    /* Tabs clearly visible in vibrant pink */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.85);
        padding: 7px;
        border-radius: 18px;
        border: 2px solid #f9a8d4;
        box-shadow: 0 4px 14px rgba(236, 72, 153, 0.12);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 13px;
        padding: 9px 16px;
        background: #fff1f5;
        border: 1px solid #fbcfe8;
        transition: all 0.2s ease;
    }
    .stTabs [data-baseweb="tab"] p,
    .stTabs [data-baseweb="tab"] span {
        color: #831843 !important;
        font-weight: 700 !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #ec4899, #ff4d79) !important;
        border-color: #db2777 !important;
        box-shadow: 0 4px 12px rgba(236, 72, 153, 0.35);
    }
    .stTabs [aria-selected="true"] p,
    .stTabs [aria-selected="true"] span {
        color: #ffffff !important;
    }

    .hero-box {
        background: rgba(255, 255, 255, 0.9);
        border: 2px solid #f472b6;
        border-radius: 24px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 10px 28px rgba(236, 72, 153, 0.16);
        margin-bottom: 16px;
    }

    .hug-msg-box {
        background: rgba(255, 255, 255, 0.94);
        border: 2px solid #fbcfe8;
        border-left: 6px solid #ec4899;
        border-radius: 16px;
        padding: 18px 22px;
        font-size: 1.08rem;
        line-height: 1.6;
        color: #500724 !important;
        box-shadow: 0 6px 20px rgba(236, 72, 153, 0.14);
        margin: 12px 0;
    }

    .story-card {
        background: rgba(255, 255, 255, 0.94);
        border: 2px solid #f9a8d4;
        border-radius: 20px;
        padding: 20px 24px;
        font-size: 1.05rem;
        line-height: 1.72;
        color: #500724 !important;
        box-shadow: 0 8px 24px rgba(236, 72, 153, 0.14);
        margin: 12px 0;
    }

    .party-card {
        background: linear-gradient(135deg, #ffffff 0%, #fff1f5 55%, #ffe4ef 100%);
        border: 2.5px solid #ec4899;
        border-radius: 22px;
        padding: 16px 20px;
        color: #500724 !important;
        box-shadow: 0 10px 24px rgba(236, 72, 153, 0.18);
        margin-bottom: 10px;
    }

    .arcade-hud {
        background: linear-gradient(90deg, #db2777, #ec4899, #f43f5e);
        border: 2px solid #fbcfe8;
        border-radius: 16px;
        padding: 12px 18px;
        margin-bottom: 12px;
        color: #ffffff !important;
        box-shadow: 0 6px 18px rgba(219, 39, 119, 0.28);
    }
    .arcade-hud span {
        color: #ffffff !important;
    }

    .reason-pill {
        background: linear-gradient(90deg, #ec4899, #fb7185);
        color: #ffffff !important;
        padding: 16px 20px;
        border-radius: 18px;
        font-weight: 700;
        text-align: center;
        margin: 12px 0;
        box-shadow: 0 6px 16px rgba(236, 72, 153, 0.3);
    }

    /* Buttons always sharp and visible */
    div.stButton > button[kind="secondary"] {
        background-color: #ffffff !important;
        color: #9d174d !important;
        border: 2px solid #f472b6 !important;
        border-radius: 16px !important;
        font-weight: 700 !important;
    }
    div.stButton > button[kind="secondary"] p {
        color: #9d174d !important;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #ec4899, #ff4d79) !important;
        color: #ffffff !important;
        border: 2px solid #be185d !important;
        border-radius: 16px !important;
        font-weight: 700 !important;
    }
    div.stButton > button[kind="primary"] p {
        color: #ffffff !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(236, 72, 153, 0.28);
    }

    .badge-pill {
        display: inline-block;
        background: linear-gradient(90deg, #ec4899, #ff4d79);
        color: #ffffff !important;
        padding: 5px 13px;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 700;
        margin: 4px;
    }

    /* Sidebar pink */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fff1f5 0%, #ffe4ec 100%);
        border-right: 2px solid #f9a8d4;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# INTERACTIVE HUMAN AVATARS (EXPRESSIONS + POSES/SHAPES CHANGE!)
# ==============================================================================
def get_human_avatar_svg(
    who: str = "rahul",
    expression: str = "happy",
    pose: str = "stand",
    holding: str = "none",
    width: int = 132,
    height: int = 156,
):
    """
    Male ('rahul') & Female ('hala') avatars with RAHUL / HALA written on shirts.
    expressions: 'happy', 'blush', 'sleepy', 'excited', 'wink', 'love', 'shy'
    poses: 'stand', 'lean_right', 'lean_left', 'cheers', 'hug_close', 'jump'
    holding: 'none', 'hot_chocolate', 'chips', 'shawarma', 'gift', 'flower'
    """
    is_hala = who.lower() == "hala"
    skin = "#f6c8a8" if is_hala else "#ecc09d"
    skin_shadow = "#e6ae87" if is_hala else "#d9a47c"
    shirt_main = "#ec4899" if is_hala else "#3b82f6"
    shirt_dark = "#be185d" if is_hala else "#1d4ed8"
    shirt_text = "HALA" if is_hala else "RAHUL"

    # Pose transforms (changes shape/leaning/angle dynamically!)
    body_transform = ""
    left_arm_svg = f'<ellipse cx="23" cy="100" rx="8" ry="16" transform="rotate(18 23 100)" fill="{skin}"/>'
    right_arm_svg = f'<ellipse cx="87" cy="100" rx="8" ry="16" transform="rotate(-18 87 100)" fill="{skin}"/>'

    if pose == "lean_right":
        body_transform = 'transform="rotate(7 55 110)"'
        right_arm_svg = f'<ellipse cx="90" cy="86" rx="8" ry="16" transform="rotate(-55 90 86)" fill="{skin}"/>'
    elif pose == "lean_left":
        body_transform = 'transform="rotate(-7 55 110)"'
        left_arm_svg = f'<ellipse cx="20" cy="86" rx="8" ry="16" transform="rotate(55 20 86)" fill="{skin}"/>'
    elif pose == "cheers":
        if is_hala:
            left_arm_svg = f'<ellipse cx="18" cy="82" rx="8" ry="16" transform="rotate(62 18 82)" fill="{skin}"/>'
        else:
            right_arm_svg = f'<ellipse cx="92" cy="82" rx="8" ry="16" transform="rotate(-62 92 82)" fill="{skin}"/>'
    elif pose == "hug_close":
        body_transform = 'transform="scale(1.04) translate(-2, -3)"'
        left_arm_svg = f'<ellipse cx="18" cy="92" rx="8" ry="17" transform="rotate(48 18 92)" fill="{skin}"/>'
        right_arm_svg = f'<ellipse cx="92" cy="92" rx="8" ry="17" transform="rotate(-48 92 92)" fill="{skin}"/>'
    elif pose == "jump":
        body_transform = 'transform="translate(0, -6) scale(1.03)"'
        left_arm_svg = f'<ellipse cx="17" cy="76" rx="8" ry="16" transform="rotate(115 17 76)" fill="{skin}"/>'
        right_arm_svg = f'<ellipse cx="93" cy="76" rx="8" ry="16" transform="rotate(-115 93 76)" fill="{skin}"/>'

    # Hair
    if is_hala:
        hair_back = '<path d="M22 50 Q16 95 25 118 L85 118 Q94 95 88 50 Q85 16 55 16 Q25 16 22 50 Z" fill="#2c1810"/>'
        hair_front = """
        <path d="M27 42 Q38 22 55 24 Q74 22 83 42 Q76 31 55 32 Q35 31 27 42 Z" fill="#2c1810"/>
        <circle cx="77" cy="27" r="5" fill="#fde047"/>
        <circle cx="77" cy="27" r="2.3" fill="#ec4899"/>
        """
        lashes = '<path d="M39 49 L36 46 M71 49 L74 46" stroke="#1e1b18" stroke-width="1.8" stroke-linecap="round"/>'
    else:
        hair_back = ""
        hair_front = """
        <path d="M28 45 Q27 20 55 18 Q84 20 82 45 Q75 30 62 31 Q52 24 41 31 Q33 32 28 45 Z" fill="#1e1b18"/>
        <path d="M40 23 Q55 12 72 24" stroke="#332924" stroke-width="3" fill="none" stroke-linecap="round"/>
        """
        lashes = ""

    # Eyes
    if expression == "sleepy":
        eyes = '<path d="M39 51 Q44 55 49 51" stroke="#1e1b18" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M61 51 Q66 55 71 51" stroke="#1e1b18" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    elif expression == "shy":
        eyes = '<path d="M39 51 Q44 45 49 51" stroke="#1e1b18" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M61 51 Q66 45 71 51" stroke="#1e1b18" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    elif expression == "wink":
        eyes = '<circle cx="44" cy="50" r="3.6" fill="#1e1b18"/><circle cx="42.8" cy="48.8" r="1.3" fill="white"/><path d="M61 51 Q66 47 71 51" stroke="#1e1b18" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    elif expression == "love":
        eyes = '<text x="38" y="54" font-size="11">😍</text><text x="60" y="54" font-size="11">💖</text>'
    elif expression == "excited":
        eyes = '<text x="39" y="54" font-size="11">✨</text><text x="61" y="54" font-size="11">✨</text>'
    else:
        eyes = '<circle cx="44" cy="50" r="3.6" fill="#1e1b18"/><circle cx="42.8" cy="48.8" r="1.3" fill="white"/><circle cx="66" cy="50" r="3.6" fill="#1e1b18"/><circle cx="64.8" cy="48.8" r="1.3" fill="white"/>'

    blush_opacity = "0.92" if expression in ("blush", "shy", "love", "excited") else "0.48"
    if expression == "sleepy":
        mouth = '<circle cx="55" cy="63" r="3.2" fill="#881337"/>'
    elif expression in ("excited", "love"):
        mouth = '<path d="M47 60 Q55 69 63 60 Z" fill="#be123c" stroke="#1e1b18" stroke-width="1.4"/>'
    elif expression == "wink":
        mouth = '<path d="M48 61 Q55 66 63 59" stroke="#7f1d1d" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    else:
        mouth = '<path d="M47 61 Q55 67 63 61" stroke="#7f1d1d" stroke-width="2.4" fill="none" stroke-linecap="round"/>'

    prop_svg = ""
    if holding == "hot_chocolate":
        prop_x = "4" if is_hala else "80"
        prop_svg = f"""
        <g transform="translate({prop_x}, 78)">
          <path d="M4 -4 Q2 -10 5 -15 M11 -4 Q9 -10 12 -15" stroke="#ffffff" stroke-width="2" fill="none" opacity="0.95" stroke-linecap="round"/>
          <rect x="0" y="0" width="18" height="18" rx="4" fill="#fde68a" stroke="#78350f" stroke-width="1.5"/>
          <path d="M18 4 Q24 4 24 9 Q24 14 18 14" stroke="#fde68a" stroke-width="2.5" fill="none"/>
          <rect x="2" y="1" width="14" height="4" rx="2" fill="#451a03"/>
          <circle cx="7" cy="2" r="2.2" fill="#fff"/>
          <circle cx="12" cy="2" r="2.2" fill="#fff"/>
        </g>
        """
    elif holding == "chips":
        prop_x = "5" if is_hala else "80"
        prop_svg = f"""
        <g transform="translate({prop_x}, 76)">
          <rect x="0" y="0" width="20" height="24" rx="4" fill="#facc15" stroke="#ca8a04" stroke-width="1.6"/>
          <circle cx="10" cy="12" r="6" fill="#fef9c3"/>
          <text x="5" y="15" font-size="10">🍋</text>
        </g>
        """
    elif holding == "shawarma":
        prop_x = "3" if is_hala else "79"
        prop_svg = f"""
        <g transform="translate({prop_x}, 78)">
          <rect x="0" y="2" width="22" height="13" rx="6" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
          <rect x="11" y="2" width="11" height="13" rx="2" fill="#ffffff"/>
          <circle cx="5" cy="7" r="2.5" fill="#22c55e"/>
          <circle cx="8" cy="10" r="2.5" fill="#ef4444"/>
        </g>
        """
    elif holding == "gift":
        prop_x = "4" if is_hala else "79"
        prop_svg = f"""
        <g transform="translate({prop_x}, 78)">
          <rect x="0" y="4" width="20" height="16" rx="3" fill="#f43f5e" stroke="#fff" stroke-width="1.4"/>
          <rect x="8" y="4" width="4" height="16" fill="#fde047"/>
          <rect x="0" y="10" width="20" height="4" fill="#fde047"/>
        </g>
        """

    return f"""
    <svg viewBox="0 0 110 135" width="{width}" height="{height}">
      <g {body_transform}>
        {hair_back}
        <rect x="47" y="72" width="16" height="14" rx="4" fill="{skin_shadow}"/>
        {left_arm_svg}
        {right_arm_svg}
        <path d="M26 86 Q55 78 84 86 L88 128 Q55 133 22 128 Z" fill="{shirt_main}" stroke="{shirt_dark}" stroke-width="2"/>
        <path d="M44 82 Q55 90 66 82" fill="none" stroke="{shirt_dark}" stroke-width="2.5"/>
        <rect x="29" y="96" width="52" height="18" rx="6" fill="rgba(255,255,255,0.24)"/>
        <text x="55" y="109" text-anchor="middle" fill="#ffffff" font-family="Quicksand, Arial, sans-serif" font-weight="800" font-size="11.5" letter-spacing="0.8">{shirt_text}</text>
        <circle cx="29" cy="52" r="5.5" fill="{skin_shadow}"/>
        <circle cx="81" cy="52" r="5.5" fill="{skin_shadow}"/>
        <ellipse cx="55" cy="49" rx="25" ry="26" fill="{skin}"/>
        <path d="M39 42 Q44 39 49 42" stroke="#1e1b18" stroke-width="2" fill="none" stroke-linecap="round"/>
        <path d="M61 42 Q66 39 71 42" stroke="#1e1b18" stroke-width="2" fill="none" stroke-linecap="round"/>
        {lashes}
        {eyes}
        <ellipse cx="38" cy="58" rx="5.5" ry="3.2" fill="#fb7185" opacity="{blush_opacity}"/>
        <ellipse cx="72" cy="58" rx="5.5" ry="3.2" fill="#fb7185" opacity="{blush_opacity}"/>
        <path d="M55 52 Q57 56 54 57" stroke="{skin_shadow}" stroke-width="1.8" fill="none" stroke-linecap="round"/>
        {mouth}
        {hair_front}
        {prop_svg}
      </g>
    </svg>
    """


# ==============================================================================
# CUTE CLICKABLE PINK SNOWGLOBE / LOVE-TICKET COUNTDOWN (RAHUL TIME & HALA TIME)
# ==============================================================================
def render_dual_countdown(preview_mode: str):
    """
    Cute pink romantic countdown widget for Rahul Time & Hala Time.
    Clicking either clock or the center heart badge pops sweet surprise messages!
    """
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body {
        margin: 0;
        font-family: 'Quicksand', system-ui, sans-serif;
        background: transparent;
        overflow: hidden;
      }
      .ticket {
        position: relative;
        width: 100%;
        border-radius: 26px;
        background: linear-gradient(135deg, #fff0f6 0%, #ffd6e7 52%, #fbcfe8 100%);
        border: 3px dashed #ec4899;
        padding: 16px 18px;
        box-sizing: border-box;
        box-shadow: 0 10px 28px rgba(236, 72, 153, 0.22);
        overflow: hidden;
      }
      canvas#fwCanvas {
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: 1;
      }
      .content { position: relative; z-index: 2; }
      .banner {
        text-align: center;
        font-weight: 800;
        font-size: 16px;
        color: #9d174d;
        margin-bottom: 12px;
      }
      .row {
        display: grid;
        grid-template-columns: 1fr auto 1fr;
        gap: 12px;
        align-items: center;
      }
      .clock-card {
        background: rgba(255, 255, 255, 0.92);
        border: 2.5px solid #f472b6;
        border-radius: 20px;
        padding: 13px 12px;
        text-align: center;
        cursor: pointer;
        transition: transform 0.18s ease, box-shadow 0.18s ease;
        box-shadow: 0 5px 16px rgba(236, 72, 153, 0.15);
      }
      .clock-card:hover {
        transform: translateY(-3px) scale(1.015);
        box-shadow: 0 8px 20px rgba(236, 72, 153, 0.28);
      }
      .clock-card.rahul { border-color: #60a5fa; }
      .clock-card.hala  { border-color: #ec4899; }
      .who-title { font-size: 15px; font-weight: 800; margin-bottom: 3px; }
      .live-now { font-size: 12px; color: #831843; font-weight: 700; margin-bottom: 8px; }
      .digits {
        font-size: 22px;
        font-weight: 800;
        letter-spacing: 0.8px;
        color: #ffffff;
        background: linear-gradient(90deg, #ec4899, #ff4d79);
        border-radius: 13px;
        padding: 8px 6px;
        margin-bottom: 7px;
      }
      .clock-card.rahul .digits {
        background: linear-gradient(90deg, #3b82f6, #ec4899);
      }
      .status-pill {
        display: inline-block;
        font-size: 11.5px;
        font-weight: 800;
        padding: 3px 10px;
        border-radius: 999px;
        background: #fce7f3;
        color: #9d174d;
      }
      .center-heart-btn {
        background: linear-gradient(135deg, #ff4d79, #ec4899);
        color: white;
        border: 3px solid #ffffff;
        width: 66px;
        height: 66px;
        border-radius: 50%;
        font-size: 26px;
        cursor: pointer;
        box-shadow: 0 6px 18px rgba(236, 72, 153, 0.35);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        animation: pulseHeart 1.5s infinite ease-in-out;
      }
      .center-heart-btn span { font-size: 9px; font-weight: 800; margin-top: -2px; }
      @keyframes pulseHeart {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.09); }
      }
      .click-msg-box {
        margin-top: 12px;
        background: #ffffff;
        border: 2px solid #ec4899;
        border-radius: 16px;
        padding: 9px 14px;
        text-align: center;
        color: #831843;
        font-weight: 800;
        font-size: 13.5px;
        box-shadow: 0 4px 12px rgba(236, 72, 153, 0.16);
      }
      @media (max-width: 640px) {
        .row { grid-template-columns: 1fr; }
        .center-heart-btn { margin: 0 auto; }
      }
    </style>
    </head>
    <body>
      <div class="ticket" id="ticketBox">
        <canvas id="fwCanvas"></canvas>
        <div class="content">
          <div class="banner" id="mainBanner">🎀 Cute Love-Ticket Countdown to 2027 (Tap Any Card for a Sweet Note!) 🎀</div>
          <div class="row">
            <div class="clock-card rahul" onclick="popMessage('rahul')">
              <div class="who-title" style="color:#1d4ed8;">💙 Rahul Time</div>
              <div class="live-now" id="rahulNow">Loading...</div>
              <div class="digits" id="rahulCd">--h : --m : --s</div>
              <div class="status-pill" id="rahulStatus">Tap me for a message! 💌</div>
            </div>

            <button class="center-heart-btn" onclick="popMessage('heart')" title="Tap for a love note!">
              💖<span>TAP ME</span>
            </button>

            <div class="clock-card hala" onclick="popMessage('hala')">
              <div class="who-title" style="color:#be185d;">💖 Hala Time</div>
              <div class="live-now" id="halaNow">Loading...</div>
              <div class="digits" id="halaCd">--h : --m : --s</div>
              <div class="status-pill" id="halaStatus">Tap me for a smile! ✨</div>
            </div>
          </div>
          <div class="click-msg-box" id="clickMsgBox">
            ✨ Tap <b>Rahul Time</b>, the <b>Pink Heart</b>, or <b>Hala Time</b> to pop a romantic surprise message! ✨
          </div>
        </div>
      </div>

      <script>
        const PREVIEW_MODE = __PREVIEW_MODE__;
        const RAHUL_TARGET_UTC = Date.UTC(2027, 0, 1, 0, 0, 0) - (5.5 * 3600 * 1000);
        const HALA_TARGET_UTC  = Date.UTC(2027, 0, 1, 0, 0, 0) - (3.0 * 3600 * 1000);

        const rahulMsgs = [
          "💙 Rahul Time says: Every second on this clock is spent missing you!",
          "☕ Rahul Time says: Counting down the minutes till I hear your cute laugh!",
          "🚀 Rahul Time says: Even when I hit 2027 first, I'm waiting right by the door for you!",
          "🤗 Rahul Time says: Sending 100 forehead kisses across the clock right now!"
        ];
        const halaMsgs = [
          "💖 Hala Time says: The prettiest girl in the universe lives in this timezone!",
          "🍋 Hala Time says: Reminder that you deserve lemon chips, hot chocolate & endless hugs!",
          "🌹 Hala Time says: Counting down to the happiest 2027 for my Balwah!",
          "✨ Hala Time says: You make every hour feel magical just by smiling!"
        ];
        const heartMsgs = [
          "💗 No matter the 2h 30m gap, my heart beats on Hala Time!",
          "🥂 Next New Year: Zero screens, just real hot chocolate & tight hugs!",
          "💌 Secret Note: Rahul fell even harder for you while making this pink countdown!",
          "🎆 Spoiler Alert: 2027 is going to be OUR sweetest year yet!"
        ];
        let mIdx = { rahul: 0, hala: 0, heart: 0 };

        function popMessage(who) {
          const box = document.getElementById("clickMsgBox");
          if (who === "rahul") {
            box.innerText = rahulMsgs[mIdx.rahul % rahulMsgs.length];
            mIdx.rahul++;
          } else if (who === "hala") {
            box.innerText = halaMsgs[mIdx.hala % halaMsgs.length];
            mIdx.hala++;
          } else {
            box.innerText = heartMsgs[mIdx.heart % heartMsgs.length];
            mIdx.heart++;
          }
          spawnBurst();
        }

        function fmtClock(utcMs, offsetHours) {
          const d = new Date(utcMs + offsetHours * 3600 * 1000);
          const months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
          let h = d.getUTCHours();
          const ampm = h >= 12 ? "PM" : "AM";
          h = h % 12 || 12;
          const m = String(d.getUTCMinutes()).padStart(2, "0");
          const s = String(d.getUTCSeconds()).padStart(2, "0");
          return `Now: ${months[d.getUTCMonth()]} ${d.getUTCDate()} • ${h}:${m}:${s} ${ampm}`;
        }

        function fmtDiff(ms) {
          if (ms <= 0) return "🎉 2027 IS HERE! 🎉";
          const totalSec = Math.floor(ms / 1000);
          const days = Math.floor(totalSec / 86400);
          const hrs = Math.floor((totalSec % 86400) / 3600);
          const mins = Math.floor((totalSec % 3600) / 60);
          const secs = totalSec % 60;
          const hh = String(hrs).padStart(2, "0");
          const mm = String(mins).padStart(2, "0");
          const ss = String(secs).padStart(2, "0");
          return days > 0 ? `${days}d : ${hh}h : ${mm}m : ${ss}s` : `${hh}h : ${mm}m : ${ss}s`;
        }

        let fireworksActive = false;

        function tick() {
          let nowUtc = Date.now();
          if (PREVIEW_MODE === "rahul_2027") nowUtc = RAHUL_TARGET_UTC + 15000;
          else if (PREVIEW_MODE === "both_2027") nowUtc = HALA_TARGET_UTC + 15000;

          document.getElementById("rahulNow").innerText = fmtClock(nowUtc, 5.5);
          document.getElementById("halaNow").innerText = fmtClock(nowUtc, 3.0);

          const rDiff = RAHUL_TARGET_UTC - nowUtc;
          const hDiff = HALA_TARGET_UTC - nowUtc;

          document.getElementById("rahulCd").innerText = fmtDiff(rDiff);
          document.getElementById("halaCd").innerText = fmtDiff(hDiff);

          if (rDiff <= 0 && hDiff > 0) {
            document.getElementById("rahulStatus").innerText = "🚀 Rahul is in 2027! (Tap me!)";
            document.getElementById("halaStatus").innerText = "⏳ Almost midnight! (Tap me!)";
            document.getElementById("mainBanner").innerText = "✨ Rahul Entered 2027 First & Is Waiting With Hot Chocolate! ✨";
            fireworksActive = true;
          } else if (rDiff <= 0 && hDiff <= 0) {
            document.getElementById("rahulStatus").innerText = "🥂 Happy 2027! (Tap me!)";
            document.getElementById("halaStatus").innerText = "🥂 Happy 2027! (Tap me!)";
            document.getElementById("mainBanner").innerText = "🎆 HAPPY NEW YEAR 2027 RAHUL & HALA! 🎆";
            fireworksActive = true;
          } else {
            document.getElementById("rahulStatus").innerText = "💌 Tap me for a note!";
            document.getElementById("halaStatus").innerText = "✨ Tap me for a smile!";
            fireworksActive = false;
          }
        }

        const canvas = document.getElementById("fwCanvas");
        const ctx = canvas.getContext("2d");
        let particles = [];
        function resizeCanvas() {
          canvas.width = canvas.offsetWidth;
          canvas.height = canvas.offsetHeight;
        }
        window.addEventListener("resize", resizeCanvas);
        resizeCanvas();

        function spawnBurst() {
          const x = Math.random() * canvas.width;
          const y = Math.random() * (canvas.height * 0.6) + 20;
          const colors = ["#ec4899", "#f43f5e", "#f59e0b", "#3b82f6", "#a855f7"];
          const col = colors[Math.floor(Math.random() * colors.length)];
          for (let i = 0; i < 22; i++) {
            const ang = (Math.PI * 2 * i) / 22;
            const spd = Math.random() * 2.5 + 1;
            particles.push({ x, y, vx: Math.cos(ang)*spd, vy: Math.sin(ang)*spd, alpha: 1, color: col });
          }
        }

        function animateFw() {
          ctx.clearRect(0, 0, canvas.width, canvas.height);
          if (fireworksActive && Math.random() < 0.08) spawnBurst();
          particles = particles.filter(p => p.alpha > 0.03);
          for (const p of particles) {
            p.x += p.vx; p.y += p.vy; p.vy += 0.035; p.alpha *= 0.96;
            ctx.globalAlpha = p.alpha;
            ctx.fillStyle = p.color;
            ctx.beginPath();
            ctx.arc(p.x, p.y, 2.8, 0, Math.PI * 2);
            ctx.fill();
          }
          ctx.globalAlpha = 1;
          requestAnimationFrame(animateFw);
        }

        tick();
        setInterval(tick, 1000);
        animateFw();
      </script>
    </body>
    </html>
    """
    mode_map = {
        "Live Real-Time 🕰️": "live",
        "Preview: Rahul in 2027 🚀": "rahul_2027",
        "Preview: Midnight Fireworks 🎆": "both_2027",
    }
    html = html_template.replace("__PREVIEW_MODE__", json.dumps(mode_map.get(preview_mode, "live")))
    components.html(html, height=320)


# ==============================================================================
# INTERACTIVE MIDNIGHT DATE STAGE (CHANGING EXPRESSIONS + POSES + PINK DECOR)
# ==============================================================================
def render_new_year_date_stage(action: str, toast_count: int):
    """
    Interactive pink romantic date stage! Both avatars change expressions, poses,
    and spacing/shapes based on the selected interaction + direct avatar taps!
    """
    r_expr, h_expr = "happy", "happy"
    r_pose, h_pose = "stand", "stand"
    r_hold, h_hold = "hot_chocolate", "hot_chocolate"
    gap_px = "16px"
    center_fx = "💖"
    scene_caption = f"Tap Rahul or Hala—or choose a treat or romantic conversation! (Toasts: {toast_count})"

    if action == "toast":
        r_expr, h_expr = "wink", "excited"
        r_pose, h_pose = "cheers", "cheers"
        r_hold, h_hold = "hot_chocolate", "hot_chocolate"
        gap_px = "4px"
        center_fx = "☕💥🍫"
        scene_caption = "CLINK! Extra-marshmallow Hot Chocolate cheers to 2027 together! 🥂💗"
    elif action == "chips":
        r_expr, h_expr = "happy", "love"
        r_pose, h_pose = "lean_right", "jump"
        r_hold, h_hold = "chips", "chips"
        gap_px = "10px"
        center_fx = "🍋✨"
        scene_caption = f"CRUNCH! {GIRLFRIEND_NICKNAME} & {YOUR_NAME} sharing crispy Lemon Flavour Chips! 😋"
    elif action == "shawarma":
        r_expr, h_expr = "excited", "love"
        r_pose, h_pose = "lean_right", "lean_left"
        r_hold, h_hold = "shawarma", "shawarma"
        gap_px = "8px"
        center_fx = "🌯❤️"
        scene_caption = "Midnight Shawarma feast! Extra garlic sauce, double happiness! 🔥"
    elif action == "kiss":
        r_expr, h_expr = "wink", "shy"
        r_pose, h_pose = "lean_right", "stand"
        r_hold, h_hold = "none", "hot_chocolate"
        gap_px = "-12px"
        center_fx = "💋💗"
        scene_caption = f"*Mwah!* Soft New Year forehead kiss for my {GIRLFRIEND_NICKNAME}! 🥰"
    elif action == "hug":
        r_expr, h_expr = "love", "shy"
        r_pose, h_pose = "hug_close", "hug_close"
        r_hold, h_hold = "none", "none"
        gap_px = "-22px"
        center_fx = "💞"
        scene_caption = f"Tight zero-escape midnight hug! {YOUR_NAME} & {GIRLFRIEND_NAME} wrapped in warmth! 🤗"
    elif action == "gift":
        r_expr, h_expr = "wink", "excited"
        r_pose, h_pose = "lean_right", "jump"
        r_hold, h_hold = "gift", "gift"
        gap_px = "6px"
        center_fx = "🎁💖"
        scene_caption = f"Surprise 2027 gift delivery unlocked for {GIRLFRIEND_NAME}! ✨"
    elif action == "song":
        r_expr, h_expr = "blush", "blush"
        r_pose, h_pose = "lean_right", "lean_left"
        r_hold, h_hold = "none", "none"
        gap_px = "-6px"
        center_fx = "🎶💗🎶"
        scene_caption = "Slow-dancing under pink stars to our favorite midnight love song! 🎵"
    elif action == "whisper":
        r_expr, h_expr = "love", "blush"
        r_pose, h_pose = "lean_right", "stand"
        r_hold, h_hold = "hot_chocolate", "hot_chocolate"
        gap_px = "-10px"
        center_fx = "💬💘"
        scene_caption = f"{YOUR_NAME} whispered a secret New Year promise right into {GIRLFRIEND_NAME}'s ear! 🥰"

    rahul_svg = get_human_avatar_svg("rahul", expression=r_expr, pose=r_pose, holding=r_hold, width=136, height=162)
    hala_svg = get_human_avatar_svg("hala", expression=h_expr, pose=h_pose, holding=h_hold, width=136, height=162)

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body {{ margin:0; font-family:'Quicksand', system-ui, sans-serif; background:transparent; overflow:hidden; }}
      .stage {{
        position:relative; width:100%; height:310px; border-radius:24px;
        background: linear-gradient(135deg, #fff1f5 0%, #ffd6e7 50%, #fbcfe8 100%);
        border: 3px solid #ec4899;
        overflow:hidden; display:flex; flex-direction:column; align-items:center;
        justify-content:space-between; padding:12px 16px; box-sizing:border-box;
        box-shadow: 0 10px 26px rgba(236, 72, 153, 0.22);
      }}
      .twinkle {{ position:absolute; font-size:16px; animation: twinkle 2s infinite ease-in-out; pointer-events:none; }}
      @keyframes twinkle {{ 0%,100%{{opacity:0.35; transform:scale(0.85);}} 50%{{opacity:1; transform:scale(1.25);}} }}
      @keyframes floatUp {{ 0%{{transform:translateY(0) scale(0.8); opacity:1;}} 100%{{transform:translateY(-140px) scale(1.45); opacity:0;}} }}
      @keyframes gentleBob {{ 0%,100%{{transform:translateY(0);}} 50%{{transform:translateY(-5px);}} }}
      .avatars-row {{
        display:flex; align-items:flex-end; justify-content:center;
        gap: {gap_px}; z-index:3; margin-top:10px;
      }}
      .avatar-btn {{
        cursor:pointer; position:relative; transition:transform 0.22s ease;
        animation: gentleBob 2.2s infinite ease-in-out; user-select:none;
      }}
      .avatar-btn:hover {{ transform: scale(1.07); }}
      .speech {{
        position:absolute; top:-26px; left:50%; transform:translateX(-50%);
        background:#ffffff; color:#831843; border:2px solid #ec4899;
        padding:4px 10px; border-radius:12px; font-size:11.5px; font-weight:800;
        white-space:nowrap; box-shadow:0 4px 12px rgba(236,72,153,0.22);
        opacity:0; transition:opacity 0.2s ease; pointer-events:none;
      }}
      .speech.show {{ opacity:1; }}
      .center-fx {{ font-size:28px; margin-bottom:60px; z-index:4; animation: gentleBob 1.3s infinite; }}
      .table-bar {{
        width:94%; background:rgba(255,255,255,0.92); border:2px solid #f472b6;
        border-radius:14px; padding:8px 14px; text-align:center;
        color:#831843; font-weight:800; font-size:13px; z-index:3;
      }}
      .pop-heart {{ position:absolute; font-size:20px; pointer-events:none; animation:floatUp 1.8s forwards ease-out; z-index:5; }}
    </style>
    </head>
    <body>
      <div class="stage" id="stage">
        <div class="twinkle" style="top:14px; left:8%;">🌸</div>
        <div class="twinkle" style="top:24px; left:22%; animation-delay:0.5s;">✨</div>
        <div class="twinkle" style="top:16px; right:18%; animation-delay:0.9s;">💖</div>
        <div class="twinkle" style="top:32px; right:7%; animation-delay:0.3s;">🎀</div>

        <div style="color:#9d174d; font-weight:800; font-size:13.5px; z-index:3;">
          🎀 Pink Midnight Date • Tap Rahul or Hala to see them react! 🎀
        </div>

        <div class="avatars-row">
          <div class="avatar-btn" onclick="tapAvatar('rahul', event)">
            <div class="speech" id="speechRahul">Happy New Year! 💙</div>
            {rahul_svg}
          </div>
          <div class="center-fx">{center_fx}</div>
          <div class="avatar-btn" onclick="tapAvatar('hala', event)">
            <div class="speech" id="speechHala">Cheers! ☕💖</div>
            {hala_svg}
          </div>
        </div>

        <div class="table-bar">{scene_caption}</div>
      </div>

      <script>
        const rahulLines = [
          "Looking gorgeous tonight! 💙",
          "Hot chocolate with you = heaven ☕",
          "Save me one lemon chip! 🍋",
          "All my hugs belong to you! ❤️"
        ];
        const halaLines = [
          "Best midnight date ever! 💖",
          "Extra marshmallows please! 🍫",
          "Now where's my shawarma?! 🌯😜",
          "Love you to 2027 & back! ✨"
        ];
        let rIdx = 0, hIdx = 0;

        function spawnHeart(x, y) {{
          const el = document.createElement("div");
          el.className = "pop-heart";
          el.innerText = Math.random() > 0.5 ? "💖" : "🌸";
          el.style.left = x + "px";
          el.style.top = y + "px";
          document.getElementById("stage").appendChild(el);
          setTimeout(() => el.remove(), 1800);
        }}

        function tapAvatar(who, evt) {{
          const stageRect = document.getElementById("stage").getBoundingClientRect();
          const x = evt.clientX - stageRect.left - 10;
          const y = evt.clientY - stageRect.top - 10;
          for (let i = 0; i < 5; i++) {{
            setTimeout(() => spawnHeart(x + (Math.random()*40 - 20), y), i * 100);
          }}
          if (who === "rahul") {{
            const b = document.getElementById("speechRahul");
            b.innerText = rahulLines[rIdx % rahulLines.length];
            rIdx++;
            b.classList.add("show");
            setTimeout(() => b.classList.remove("show"), 2300);
          }} else {{
            const b = document.getElementById("speechHala");
            b.innerText = halaLines[hIdx % halaLines.length];
            hIdx++;
            b.classList.add("show");
            setTimeout(() => b.classList.remove("show"), 2300);
          }}
        }}
      </script>
    </body>
    </html>
    """
    components.html(html, height=320)


# ==============================================================================
# GAME 1: CATCH THE 2027 SPARKS! (PINK SKY + GLOWING SNACK BADGES!)
# ==============================================================================
def render_catch_2027_sparks_game():
    """
    Pink twilight Canvas game! Every snack (especially Shawarma, Lemon Chips, Hot Choco)
    is rendered inside a bright white glowing badge with a crisp text label so 100% visible.
    """
    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body {
        margin: 0;
        font-family: 'Quicksand', system-ui, sans-serif;
        background: transparent;
        color: #500724;
        user-select: none;
        -webkit-user-select: none;
      }
      .game-box {
        width: 100%;
        max-width: 840px;
        margin: 0 auto;
        background: linear-gradient(135deg, #fff1f5, #ffe4ec);
        border: 3px solid #ec4899;
        border-radius: 22px;
        padding: 12px;
        box-sizing: border-box;
        box-shadow: 0 12px 30px rgba(236, 72, 153, 0.22);
      }
      .hud {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 10px;
        font-weight: 800;
        font-size: 14px;
      }
      .pill {
        background: #ffffff;
        color: #831843;
        padding: 6px 13px;
        border-radius: 999px;
        border: 2px solid #f472b6;
      }
      canvas#gameCanvas {
        width: 100%;
        height: 400px;
        display: block;
        border-radius: 16px;
        border: 2px solid #f472b6;
        background: linear-gradient(180deg, #fbcfe8 0%, #f472b6 55%, #db2777 100%);
        touch-action: none;
        cursor: pointer;
      }
      .controls {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
        margin-top: 10px;
      }
      .btn {
        background: linear-gradient(90deg, #ec4899, #ff4d79);
        color: white;
        border: 2px solid #be185d;
        border-radius: 12px;
        padding: 10px 18px;
        font-weight: 800;
        font-size: 14px;
        cursor: pointer;
      }
      .btn:active { transform: scale(0.96); }
      .btn-move {
        flex: 1;
        background: #ffffff;
        color: #9d174d;
        border: 2px solid #ec4899;
      }
    </style>
    </head>
    <body>
      <div class="game-box">
        <div class="hud">
          <div class="pill">✨ Score: <span id="scoreEl">0</span> / 2027</div>
          <div class="pill" id="toastMsg">Catch 🌯 Shawarma, 🍋 Chips, ☕ Hot Choco, ✨ & 💖!</div>
          <div class="pill">🔥 Combo: <span id="comboEl">x1</span></div>
        </div>
        <canvas id="gameCanvas" width="760" height="400"></canvas>
        <div class="controls">
          <button class="btn btn-move" id="leftBtn">⬅️ Move Left</button>
          <button class="btn" id="restartBtn">🔄 New Game</button>
          <button class="btn btn-move" id="rightBtn">Move Right ➡️</button>
        </div>
      </div>

      <script>
        const canvas = document.getElementById("gameCanvas");
        const ctx = canvas.getContext("2d");

        function drawRoundRect(c, x, y, w, h, r) {
          c.beginPath();
          c.moveTo(x + r, y);
          c.arcTo(x + w, y, x + w, y + h, r);
          c.arcTo(x + w, y + h, x, y + h, r);
          c.arcTo(x, y + h, x, y, r);
          c.arcTo(x, y, x + w, y, r);
          c.closePath();
        }

        let playerX = canvas.width / 2;
        const playerY = canvas.height - 64;
        let targetX = playerX;
        let score = 0;
        let combo = 1;
        let won = false;
        let items = [];
        let popups = [];
        let fwParticles = [];
        let stars = Array.from({length: 36}, () => ({
          x: Math.random() * canvas.width,
          y: Math.random() * (canvas.height - 95),
          r: Math.random() * 2 + 1,
          t: Math.random() * 6.28
        }));

        const GOOD_ITEMS = [
          { emoji: "🌯", label: "Shawarma", pts: 250, ring: "#f59e0b", msg: "🌯 Shawarma Feast! +250!" },
          { emoji: "🍋", label: "Lemon Chips", pts: 180, ring: "#eab308", msg: "🍋 Lemon Chips Crunch! +180!" },
          { emoji: "☕", label: "Hot Choco", pts: 200, ring: "#92400e", msg: "☕ Cozy Hot Chocolate! +200!" },
          { emoji: "💖", label: "Heart", pts: 200, ring: "#ec4899", msg: "💖 Love for Balwah! +200!" },
          { emoji: "✨", label: "2027", pts: 150, ring: "#a855f7", msg: "✨ 2027 Spark! +150!" }
        ];
        const BAD_ITEMS = [
          { emoji: "😴", label: "Sleepy", pts: -100, ring: "#475569", msg: "😴 Sleepy monster! Stay awake!" },
          { emoji: "🌧️", label: "Gloom", pts: -120, ring: "#334155", msg: "🌧️ 2026 Gloom! Dodge that!" }
        ];

        let keys = { left: false, right: false };

        function resetGame() {
          score = 0; combo = 1; won = false;
          items = []; popups = []; fwParticles = [];
          playerX = canvas.width / 2; targetX = playerX;
          document.getElementById("scoreEl").innerText = "0";
          document.getElementById("comboEl").innerText = "x1";
          document.getElementById("toastMsg").innerText = "Catch 🌯 Shawarma, 🍋 Chips, ☕ Hot Choco, ✨ & 💖!";
        }
        document.getElementById("restartBtn").addEventListener("click", resetGame);

        function pointerMove(clientX) {
          const rect = canvas.getBoundingClientRect();
          const scaleX = canvas.width / rect.width;
          targetX = Math.max(60, Math.min(canvas.width - 60, (clientX - rect.left) * scaleX));
        }
        canvas.addEventListener("mousemove", e => pointerMove(e.clientX));
        canvas.addEventListener("touchmove", e => { e.preventDefault(); pointerMove(e.touches[0].clientX); }, { passive: false });
        canvas.addEventListener("touchstart", e => pointerMove(e.touches[0].clientX));

        window.addEventListener("keydown", e => {
          if (e.key === "ArrowLeft" || e.key === "a") keys.left = true;
          if (e.key === "ArrowRight" || e.key === "d") keys.right = true;
        });
        window.addEventListener("keyup", e => {
          if (e.key === "ArrowLeft" || e.key === "a") keys.left = false;
          if (e.key === "ArrowRight" || e.key === "d") keys.right = false;
        });

        const lb = document.getElementById("leftBtn");
        const rb = document.getElementById("rightBtn");
        lb.addEventListener("mousedown", () => keys.left = true);
        lb.addEventListener("mouseup", () => keys.left = false);
        lb.addEventListener("mouseleave", () => keys.left = false);
        lb.addEventListener("touchstart", (e) => { e.preventDefault(); keys.left = true; });
        lb.addEventListener("touchend", () => keys.left = false);

        rb.addEventListener("mousedown", () => keys.right = true);
        rb.addEventListener("mouseup", () => keys.right = false);
        rb.addEventListener("mouseleave", () => keys.right = false);
        rb.addEventListener("touchstart", (e) => { e.preventDefault(); keys.right = true; });
        rb.addEventListener("touchend", () => keys.right = false);

        function drawMiniAvatar(cx, cy, name, shirtColor, isFemale) {
          ctx.fillStyle = shirtColor;
          drawRoundRect(ctx, cx - 22, cy + 4, 44, 34, 9);
          ctx.fill();
          ctx.strokeStyle = "#ffffff";
          ctx.lineWidth = 2;
          ctx.stroke();

          ctx.fillStyle = "#ffffff";
          ctx.font = "bold 10px Quicksand, Arial";
          ctx.textAlign = "center";
          ctx.fillText(name, cx, cy + 25);

          if (isFemale) {
            ctx.fillStyle = "#2c1810";
            drawRoundRect(ctx, cx - 19, cy - 26, 38, 36, 14);
            ctx.fill();
          }

          ctx.fillStyle = isFemale ? "#f6c8a8" : "#ecc09d";
          ctx.beginPath();
          ctx.arc(cx, cy - 12, 15, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = "#1e1b18";
          ctx.beginPath();
          ctx.arc(cx, cy - 16, 15, Math.PI, Math.PI * 2);
          ctx.fill();

          if (isFemale) {
            ctx.fillStyle = "#fde047";
            ctx.beginPath();
            ctx.arc(cx + 10, cy - 23, 3.2, 0, Math.PI * 2);
            ctx.fill();
          }

          ctx.fillStyle = "#1e1b18";
          ctx.beginPath();
          ctx.arc(cx - 5, cy - 12, 2, 0, Math.PI * 2);
          ctx.arc(cx + 5, cy - 12, 2, 0, Math.PI * 2);
          ctx.fill();

          ctx.strokeStyle = "#9f1239";
          ctx.lineWidth = 1.8;
          ctx.beginPath();
          ctx.arc(cx, cy - 8, 5, 0.15 * Math.PI, 0.85 * Math.PI);
          ctx.stroke();
        }

        function drawVisibleSnackBadge(it) {
          // Glowing white circle so EVERY snack (including Shawarma!) pops clearly
          ctx.save();
          ctx.fillStyle = it.isBad ? "#f1f5f9" : "#ffffff";
          ctx.beginPath();
          ctx.arc(it.x, it.y, 21, 0, Math.PI * 2);
          ctx.fill();
          ctx.lineWidth = 3;
          ctx.strokeStyle = it.ring;
          ctx.stroke();

          // Crisp Emoji
          ctx.font = "23px Arial";
          ctx.textAlign = "center";
          ctx.textBaseline = "middle";
          ctx.fillText(it.emoji, it.x, it.y + 1);

          // Mini Label Pill underneath so it is 100% unmistakable
          ctx.fillStyle = it.isBad ? "#334155" : "#831843";
          drawRoundRect(ctx, it.x - 30, it.y + 17, 60, 14, 7);
          ctx.fill();
          ctx.fillStyle = "#ffffff";
          ctx.font = "bold 9px Quicksand, Arial";
          ctx.fillText(it.label, it.x, it.y + 24);
          ctx.restore();
        }

        function spawnItem() {
          const isBad = Math.random() < 0.22;
          const def = isBad
            ? BAD_ITEMS[Math.floor(Math.random() * BAD_ITEMS.length)]
            : GOOD_ITEMS[Math.floor(Math.random() * GOOD_ITEMS.length)];
          items.push({
            x: Math.random() * (canvas.width - 80) + 40,
            y: -25,
            vy: Math.random() * 1.8 + 2.2 + (won ? 0.5 : 0),
            isBad,
            ...def
          });
        }

        function spawnFirework(x, y) {
          const cols = ["#ffffff", "#fde047", "#f43f5e", "#3b82f6", "#a855f7"];
          const col = cols[Math.floor(Math.random() * cols.length)];
          for (let i = 0; i < 24; i++) {
            const a = (Math.PI * 2 * i) / 24;
            const s = Math.random() * 3 + 1.2;
            fwParticles.push({ x, y, vx: Math.cos(a)*s, vy: Math.sin(a)*s, a: 1, col });
          }
        }

        let frame = 0;
        function loop() {
          frame++;
          ctx.clearRect(0, 0, canvas.width, canvas.height);

          // Twinkling white sparkles on pink sky
          for (const s of stars) {
            s.t += 0.04;
            ctx.globalAlpha = 0.45 + 0.5 * Math.sin(s.t);
            ctx.fillStyle = "#ffffff";
            ctx.beginPath();
            ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
            ctx.fill();
          }
          ctx.globalAlpha = 1;

          // Pink floor
          ctx.fillStyle = "rgba(255,255,255,0.28)";
          ctx.fillRect(0, canvas.height - 24, canvas.width, 24);

          if (keys.left) targetX -= 8;
          if (keys.right) targetX += 8;
          targetX = Math.max(60, Math.min(canvas.width - 60, targetX));
          playerX += (targetX - playerX) * 0.25;

          if (frame % 34 === 0) spawnItem();

          for (let i = items.length - 1; i >= 0; i--) {
            const it = items[i];
            it.y += it.vy;
            drawVisibleSnackBadge(it);

            if (Math.abs(it.x - playerX) < 56 && Math.abs(it.y - playerY) < 40) {
              if (it.isBad) {
                score = Math.max(0, score + it.pts);
                combo = 1;
                popups.push({ x: it.x, y: it.y - 16, txt: `${it.pts}`, col: "#ffffff", life: 40 });
              } else {
                score += it.pts;
                combo = Math.min(5, combo + 1);
                popups.push({ x: it.x, y: it.y - 16, txt: `+${it.pts}`, col: "#fef08a", life: 40 });
                if (score >= 2027 && !won) {
                  won = true;
                  spawnFirework(canvas.width * 0.3, 110);
                  spawnFirework(canvas.width * 0.7, 100);
                }
              }
              document.getElementById("scoreEl").innerText = score;
              document.getElementById("comboEl").innerText = "x" + combo;
              document.getElementById("toastMsg").innerText = it.msg;
              items.splice(i, 1);
              continue;
            }
            if (it.y > canvas.height + 30) items.splice(i, 1);
          }

          drawMiniAvatar(playerX - 24, playerY, "RAHUL", "#3b82f6", false);
          drawMiniAvatar(playerX + 24, playerY, "HALA", "#ec4899", true);

          for (let i = popups.length - 1; i >= 0; i--) {
            const p = popups[i];
            p.y -= 1.2; p.life--;
            ctx.fillStyle = p.col;
            ctx.font = "bold 17px Quicksand, Arial";
            ctx.textAlign = "center";
            ctx.fillText(p.txt, p.x, p.y);
            if (p.life <= 0) popups.splice(i, 1);
          }

          if (won) {
            if (frame % 28 === 0) spawnFirework(Math.random() * canvas.width, Math.random() * 160 + 35);
            ctx.fillStyle = "rgba(255, 255, 255, 0.92)";
            drawRoundRect(ctx, canvas.width / 2 - 220, 14, 440, 56, 14);
            ctx.fill();
            ctx.strokeStyle = "#ec4899";
            ctx.lineWidth = 2.5;
            ctx.stroke();
            ctx.fillStyle = "#be185d";
            ctx.font = "bold 17px Quicksand, Arial";
            ctx.textAlign = "center";
            ctx.fillText("🎆 2027 UNLOCKED! HAPPY NEW YEAR HALA! 🎆", canvas.width / 2, 39);
            ctx.fillStyle = "#831843";
            ctx.font = "bold 12px Quicksand, Arial";
            ctx.fillText("Keep catching Shawarma & Lemon Chips or press New Game!", canvas.width / 2, 57);
          }

          for (let i = fwParticles.length - 1; i >= 0; i--) {
            const f = fwParticles[i];
            f.x += f.vx; f.y += f.vy; f.vy += 0.04; f.a *= 0.96;
            ctx.globalAlpha = f.a;
            ctx.fillStyle = f.col;
            ctx.beginPath();
            ctx.arc(f.x, f.y, 2.8, 0, Math.PI * 2);
            ctx.fill();
            if (f.a < 0.04) fwParticles.splice(i, 1);
          }
          ctx.globalAlpha = 1;
          requestAnimationFrame(loop);
        }

        loop();
      </script>
    </body>
    </html>
    """
    components.html(html, height=505)


# ==============================================================================
# GAME 2: TIME-PORTAL RESCUE (PINK AURORA ARCADE + MORE INTERACTIVENESS!)
# ==============================================================================
def render_portal_arcade_scene(stage: int):
    r_expr = "love" if stage >= 4 else ("sleepy" if stage == 2 else "happy")
    h_expr = "shy" if stage == 5 else ("excited" if stage == 4 else "happy")
    r_pose = "hug_close" if stage == 5 else ("cheers" if stage == 4 else "stand")
    h_pose = "hug_close" if stage == 5 else ("cheers" if stage == 4 else "stand")
    r_hold = "hot_chocolate" if stage >= 4 else ("gift" if stage == 3 else "none")
    h_hold = "hot_chocolate" if stage >= 4 else "chips"

    rahul_svg = get_human_avatar_svg("rahul", expression=r_expr, pose=r_pose, holding=r_hold, width=120, height=144)
    hala_svg = get_human_avatar_svg("hala", expression=h_expr, pose=h_pose, holding=h_hold, width=120, height=144)

    if stage == 1:
        bg = "linear-gradient(135deg, #fbcfe8 0%, #f472b6 50%, #ec4899 100%)"
        mid = '<div style="font-size:38px; margin-bottom:46px; animation: spin 3s linear infinite;">🌀</div>'
        r_tag, h_tag = "I'm in 2027! Come here!", "Still in 2026! ⏳"
        banner = "LEVEL 1: PINK TIME PORTAL OPENED!"
    elif stage == 2:
        bg = "linear-gradient(135deg, #fce7f3 0%, #f9a8d4 55%, #db2777 100%)"
        mid = '<div style="font-size:32px; margin-bottom:52px;">☕⚡</div>'
        r_tag, h_tag = "2:15 AM... fighting sleep! 😴", "Stay awake for me! 💖"
        banner = "LEVEL 2: STAY AWAKE FOR HALA TIME!"
    elif stage == 3:
        bg = "linear-gradient(135deg, #fff1f5 0%, #fbcfe8 50%, #ec4899 100%)"
        mid = '<div style="font-size:32px; margin-bottom:50px;">🍋🌯☕</div>'
        r_tag, h_tag = "Teleporting your favorites!", "Yay! Shawarma & Chips!! 🥰"
        banner = "LEVEL 3: PACK THE 2027 FEAST!"
    elif stage == 4:
        bg = "linear-gradient(135deg, #fbcfe8 0%, #ec4899 55%, #be185d 100%)"
        mid = '<div style="font-size:34px; margin-bottom:50px;">🥂✨</div>'
        r_tag, h_tag = "Happy 2027, Balwah! 💙", "Happy 2027, Rahul! 💖"
        banner = "LEVEL 4: MIDNIGHT HOT CHOCOLATE TOAST!"
    else:
        bg = "linear-gradient(135deg, #ff4d79 0%, #ec4899 50%, #f472b6 100%)"
        mid = '<div style="font-size:34px; margin-bottom:50px;">🎆💞🎆</div>'
        r_tag, h_tag = "Together in 2027! 💍", "Best New Year Ever! 🥰"
        banner = "VICTORY: ZERO DISTANCE IN HEART!"

    hearts = "".join(
        f'<div class="heart" style="left:{10 + i*14}%; bottom:18px; animation-delay:{i*0.35}s;">{"💖" if i%2==0 else "🌸"}</div>'
        for i in range(6)
    ) if stage >= 4 else ""

    html = f"""
    <style>
      body {{ margin:0; display:flex; justify-content:center; background:transparent; font-family:'Quicksand', sans-serif; overflow:hidden; }}
      .cab {{
        width:100%; max-width:720px; height:260px; border-radius:22px; border:3px solid #be185d;
        position:relative; overflow:hidden; display:flex; flex-direction:column; align-items:center;
        justify-content:space-between; padding:10px 14px 12px 14px; box-sizing:border-box;
        background: {bg}; box-shadow: 0 10px 26px rgba(236,72,153,0.28);
      }}
      .top {{ width:100%; display:flex; justify-content:space-between; font-size:12px; font-weight:800; color:#500724; background:rgba(255,255,255,0.85); padding:4px 10px; border-radius:12px; z-index:4; }}
      .bubble {{ background:white; color:#831843; padding:3px 9px; border-radius:10px; font-size:11px; font-weight:800; border:2px solid #ec4899; margin-bottom:-4px; }}
      @keyframes bounce {{ 0%,100%{{transform:translateY(0);}} 50%{{transform:translateY(-6px);}} }}
      @keyframes spin {{ 0%{{transform:rotate(0deg);}} 100%{{transform:rotate(360deg);}} }}
      @keyframes floatUp {{ 0%{{transform:translateY(10px);opacity:0;}} 30%{{opacity:1;}} 100%{{transform:translateY(-120px);opacity:0;}} }}
      .heart {{ position:absolute; font-size:18px; animation:floatUp 2.5s infinite ease-in; z-index:5; }}
    </style>
    <div class="cab">
      <div class="top">
        <span>P1: {YOUR_NAME.upper()} TIME</span>
        <span>{banner}</span>
        <span>P2: {GIRLFRIEND_NAME.upper()} TIME</span>
      </div>
      {hearts}
      <div style="z-index:4; display:flex; align-items:flex-end; gap:14px; animation: bounce 1.8s infinite;">
        <div style="display:flex; flex-direction:column; align-items:center;">
          <div class="bubble">{r_tag}</div>
          {rahul_svg}
        </div>
        {mid}
        <div style="display:flex; flex-direction:column; align-items:center;">
          <div class="bubble" style="background:#fff1f5;">{h_tag}</div>
          {hala_svg}
        </div>
      </div>
    </div>
    """
    components.html(html, height=270)


def render_time_portal_game():
    stage = st.session_state.portal_stage
    awake = st.session_state.portal_awake
    love = st.session_state.portal_love

    st.markdown(
        f"""
        <div class="arcade-hud">
            <div style="display:flex; justify-content:space-between; font-weight:700; font-size:0.98rem;">
                <span>💖 LOVE POWER: {"999% MAX!!" if stage == 5 else f"{love}%"}</span>
                <span>🌀 PORTAL LEVEL {stage} / 5</span>
                <span>⚡ RAHUL ENERGY: {awake}%</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_portal_arcade_scene(stage)

    if stage == 1:
        st.markdown(
            f"""
            <div class="story-card">
                <b>🌀 LEVEL 1: {YOUR_NAME} Entered 2027 First!</b><br><br>
                <b>Rahul Time</b> just hit 12:00 AM Jan 1, 2027—while <b>Hala Time</b> is still 9:30 PM on Dec 31!
                {YOUR_NAME} opens a sparkling pink Time Portal so you don't spend a single minute apart.<br><br>
                <b>Step 1:</b> Unlock the Time Portal by sending a signal across:
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("📞 Call from 2027!", use_container_width=True, type="primary"):
                st.session_state.portal_stage = 2
                st.session_state.portal_awake = 55
                st.session_state.portal_log = f"📞 {YOUR_NAME}: 'Hey {GIRLFRIEND_NICKNAME}! I'm calling from the future—spoiler alert, you're still my favorite person!' 🥰"
                st.rerun()
        with c2:
            if st.button("💌 Toss a Love Note!", use_container_width=True):
                st.session_state.portal_stage = 2
                st.session_state.portal_awake = 55
                st.session_state.portal_log = f"💌 Pink love note landed right next to {GIRLFRIEND_NAME}'s hot chocolate mug! ✨"
                st.rerun()
        with c3:
            if st.button("🤗 Reach Hand Through!", use_container_width=True):
                st.session_state.portal_stage = 2
                st.session_state.portal_awake = 60
                st.session_state.portal_love = min(100, love + 10)
                st.session_state.portal_log = "🤝 Our hands met right through the pink portal! Warmest feeling ever! 💖"
                st.rerun()

    elif stage == 2:
        if st.session_state.portal_log:
            st.info(st.session_state.portal_log)
        done = len(st.session_state.portal_boosts)
        st.markdown(
            f"""
            <div class="story-card">
                <b>😴 LEVEL 2: The 2:30 AM Stay-Awake Challenge! ({done}/2 Boosts)</b><br><br>
                It's getting super late in <b>Rahul Time</b> while waiting for <b>Hala Time</b> to hit midnight!
                Pick <b>2 boosts</b> to keep {YOUR_NAME} wide awake and smiling:
            </div>
            """,
            unsafe_allow_html=True,
        )
        b1, b2, b3 = st.columns(3)
        with b1:
            d1 = "cocoa" in st.session_state.portal_boosts
            if st.button("☕ Hot Chocolate ✅" if d1 else "☕ Sip Hot Chocolate", disabled=d1, use_container_width=True):
                st.session_state.portal_boosts.add("cocoa")
                st.session_state.portal_awake = min(100, awake + 25)
                st.session_state.portal_log = "☕🍫 Warm marshmallow power! Instant energy boost!"
                st.rerun()
        with b2:
            d2 = "chips" in st.session_state.portal_boosts
            if st.button("🍋 Lemon Chips ✅" if d2 else "🍋 Crunch Lemon Chips", disabled=d2, use_container_width=True):
                st.session_state.portal_boosts.add("chips")
                st.session_state.portal_awake = min(100, awake + 25)
                st.session_state.portal_log = "🍋 Zesty lemon crunch! Nothing wakes you up faster!"
                st.rerun()
        with b3:
            d3 = "laugh" in st.session_state.portal_boosts
            if st.button("💖 Sweet Laugh ✅" if d3 else "💖 Hear Her Laugh", disabled=d3, use_container_width=True):
                st.session_state.portal_boosts.add("laugh")
                st.session_state.portal_awake = min(100, awake + 25)
                st.session_state.portal_love = min(100, love + 15)
                st.session_state.portal_log = f"💖 Hearing {GIRLFRIEND_NICKNAME} laugh instantly cured all sleepiness!"
                st.rerun()

        if done >= 2:
            if st.button("⚡ Wide Awake! Open Snack Portal →", use_container_width=True, type="primary"):
                st.session_state.portal_stage = 3
                st.session_state.portal_log = ""
                st.rerun()

    elif stage == 3:
        if st.session_state.portal_log:
            st.success(st.session_state.portal_log)
        packed = len(st.session_state.portal_snacks)
        st.markdown(
            f"""
            <div class="story-card">
                <b>🎁 LEVEL 3: Pack Your Midnight Feast! ({packed}/2 Treats Sent)</b><br><br>
                Before <b>Hala Time</b> strikes midnight, send <b>2 favorite treats</b> across the portal for your party:
            </div>
            """,
            unsafe_allow_html=True,
        )
        s1, s2, s3 = st.columns(3)
        with s1:
            p1 = "shawarma" in st.session_state.portal_snacks
            if st.button("🌯 Shawarma ✅" if p1 else "🌯 Extra-Garlic Shawarma", disabled=p1, use_container_width=True):
                st.session_state.portal_snacks.add("shawarma")
                st.session_state.portal_love = min(100, love + 10)
                st.session_state.portal_log = f"🌯 Fresh warm Shawarma teleported straight to {GIRLFRIEND_NAME}!"
                st.rerun()
        with s2:
            p2 = "lemon" in st.session_state.portal_snacks
            if st.button("🍋 Lemon Chips ✅" if p2 else "🍋 Lemon Flavour Chips", disabled=p2, use_container_width=True):
                st.session_state.portal_snacks.add("lemon")
                st.session_state.portal_love = min(100, love + 10)
                st.session_state.portal_log = "🍋 Party-size Lemon Flavour Chips delivered!"
                st.rerun()
        with s3:
            p3 = "hotchoc" in st.session_state.portal_snacks
            if st.button("☕ Hot Chocolate ✅" if p3 else "☕ Hot Chocolate x2", disabled=p3, use_container_width=True):
                st.session_state.portal_snacks.add("hotchoc")
                st.session_state.portal_love = min(100, love + 10)
                st.session_state.portal_log = "☕🍫 Two giant mugs of Hot Chocolate ready for clinking!"
                st.rerun()

        if packed >= 2:
            if st.button("🕰️ 11:59:55 PM Hala Time! Sync Clocks →", use_container_width=True, type="primary"):
                st.session_state.portal_stage = 4
                st.rerun()

    elif stage == 4:
        st.markdown(
            f"""
            <div class="story-card">
                <b>🥂 LEVEL 4: 12:00 AM Hala Time — Clocks Synced!</b><br><br>
                <b>3... 2... 1... HAPPY NEW YEAR 2027, {GIRLFRIEND_NICKNAME.upper()}!</b> 🎆<br><br>
                Both <b>Rahul Time</b> and <b>Hala Time</b> are now in 2027 together! Choose how you want to celebrate the first second of 2027:
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("☕ Clink Hot Chocolate Mugs!", use_container_width=True, type="primary"):
                st.session_state.portal_ending = f"☕🍫 You clinked steaming hot chocolate mugs and laughed under pink fireworks! Sweetest start to 2027!"
                st.session_state.portal_stage = 5
                st.balloons()
                st.rerun()
        with c2:
            if st.button("🤗 Run & Hug Rahul Forever!", use_container_width=True, type="primary"):
                st.session_state.portal_ending = f"🤗 You ran straight into {YOUR_NAME}'s arms for a tight, zero-escape midnight hug! Nobody is letting go!"
                st.session_state.portal_stage = 5
                st.balloons()
                st.rerun()
        with c3:
            if st.button("💋 Forehead Kiss Under Stars!", use_container_width=True, type="primary"):
                st.session_state.portal_ending = f"💋✨ {YOUR_NAME} gave you the softest midnight forehead kiss and whispered: 'Happy 2027, my forever girl.'"
                st.session_state.portal_stage = 5
                st.balloons()
                st.rerun()

    else:
        st.markdown(
            f"""
            <div class="hug-msg-box">
                <h3 style="margin-top:0;">🏆 TIME-PORTAL MISSION COMPLETE: BOTH IN 2027! 🎆</h3>
                {st.session_state.portal_ending}<br><br>
                <b>2027 Promise:</b> More real hugs, endless hot chocolates, lemon chips, shawarma nights, and infinite love for my {GIRLFRIEND_NICKNAME}! ❤️
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("🔄 Replay Time-Portal Rescue", use_container_width=True):
            reset_portal_game()
            st.rerun()


# ==============================================================================
# SKY LANTERN LAUNCHER (PINK TWILIGHT + RAHUL & HALA AVATARS)
# ==============================================================================
def render_sky_lanterns(wishes: list):
    rahul_svg = get_human_avatar_svg("rahul", expression="happy", pose="lean_right", width=96, height=116)
    hala_svg = get_human_avatar_svg("hala", expression="shy", pose="lean_left", width=96, height=116)

    lantern_divs = ""
    for i, w in enumerate(wishes[-6:]):
        left = 10 + (i * 15) % 78
        delay = (i * 0.8) % 3.2
        dur = 5.5 + (i % 3) * 1.1
        safe_w = w.replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
        lantern_divs += f"""
        <div class="lantern" style="left:{left}%; animation-duration:{dur}s; animation-delay:{delay}s;">
          <div class="l-body">🏮</div>
          <div class="l-text">{safe_w}</div>
        </div>
        """

    html = f"""
    <style>
      body {{ margin:0; font-family:'Quicksand', sans-serif; background:transparent; overflow:hidden; }}
      .sky {{
        position:relative; width:100%; height:295px; border-radius:22px;
        background: linear-gradient(180deg, #fbcfe8 0%, #f472b6 55%, #db2777 100%);
        border: 3px solid #be185d; overflow:hidden;
        box-shadow: 0 10px 26px rgba(236, 72, 153, 0.22);
      }}
      @keyframes floatLantern {{
        0% {{ transform: translateY(230px) scale(0.85); opacity: 0; }}
        15% {{ opacity: 1; }}
        85% {{ opacity: 1; }}
        100% {{ transform: translateY(-70px) scale(1.05); opacity: 0; }}
      }}
      .lantern {{
        position:absolute; display:flex; flex-direction:column; align-items:center;
        animation: floatLantern 6.5s infinite linear; max-width:145px; text-align:center;
      }}
      .l-body {{ font-size:28px; filter: drop-shadow(0 0 10px #fde047); }}
      .l-text {{
        background: rgba(255, 255, 255, 0.94); color:#831843; border: 1.5px solid #ec4899;
        font-size:10.5px; font-weight:800; padding:3px 7px; border-radius:9px; margin-top:2px;
      }}
      .watchers {{
        position:absolute; bottom:-6px; left:50%; transform:translateX(-50%);
        display:flex; gap:4px; z-index:4;
      }}
    </style>
    <div class="sky">
      <div style="text-align:center; color:#831843; background:rgba(255,255,255,0.8); width:fit-content; margin:8px auto; padding:4px 14px; border-radius:999px; font-weight:800; font-size:13px;">
        🏮 Floating 2027 Wishes for Rahul &amp; Hala 🏮
      </div>
      {lantern_divs}
      <div class="watchers">
        {rahul_svg}
        {hala_svg}
      </div>
    </div>
    """
    components.html(html, height=305)


# ==============================================================================
# EXISTING TEDDY ANIMATION GENERATORS (FOR HUGS & STORIES TABS)
# ==============================================================================
def get_rahul_shirt_colors():
    outfit = st.session_state.teddy_outfit
    if outfit == "Rahul's Hoodie":
        return "#4a6fa5", "#355070"
    elif outfit == "Cozy Pajamas":
        return "#8ecae6", "#219ebc"
    return "#c68b59", "#a96e40"


def get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt="#4a6fa5", accent="#355070", bow=False, sad=False, sleeping=False, extra_class=""):
    eyes = (
        '<path d="M36 46 Q40 50 44 46" stroke="#3d2314" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
        '<path d="M56 46 Q60 50 64 46" stroke="#3d2314" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
        if sleeping else
        '<circle cx="40" cy="45" r="3.5" fill="#2d1a10"/><circle cx="39" cy="44" r="1.2" fill="white"/>'
        '<circle cx="60" cy="45" r="3.5" fill="#2d1a10"/><circle cx="59" cy="44" r="1.2" fill="white"/>'
    )
    mouth = (
        '<path d="M46 58 Q50 54 54 58" stroke="#3d2314" stroke-width="2" fill="none" stroke-linecap="round"/>'
        if sad else
        '<path d="M45 55 Q50 60 55 55" stroke="#3d2314" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    )
    bow_svg = (
        '<circle cx="65" cy="24" r="4" fill="#ff4d79"/>'
        '<polygon points="65,24 75,18 75,30" fill="#ff758f"/>'
        '<polygon points="65,24 55,18 55,30" fill="#ff758f"/>'
        if bow else ""
    )
    return f"""
    <svg viewBox="0 0 100 115" width="105" height="120" class="{extra_class}">
      <circle cx="28" cy="28" r="11" fill="{fur}"/><circle cx="28" cy="28" r="6" fill="{muzzle}"/>
      <circle cx="72" cy="28" r="11" fill="{fur}"/><circle cx="72" cy="28" r="6" fill="{muzzle}"/>
      {bow_svg}
      <ellipse cx="50" cy="84" rx="23" ry="24" fill="{shirt}"/>
      <ellipse cx="50" cy="86" rx="14" ry="15" fill="{accent}" opacity="0.5"/>
      <ellipse cx="24" cy="78" rx="9" ry="15" transform="rotate(28 24 78)" fill="{fur}"/>
      <ellipse cx="76" cy="78" rx="9" ry="15" transform="rotate(-28 76 78)" fill="{fur}"/>
      <ellipse cx="36" cy="105" rx="9" ry="6" fill="{fur}"/>
      <ellipse cx="64" cy="105" rx="9" ry="6" fill="{fur}"/>
      <circle cx="50" cy="46" r="25" fill="{fur}"/>
      <ellipse cx="50" cy="53" rx="12" ry="9" fill="{muzzle}"/>
      <circle cx="33" cy="52" r="4.5" fill="#ff8fa3" opacity="0.6"/>
      <circle cx="67" cy="52" r="4.5" fill="#ff8fa3" opacity="0.6"/>
      <ellipse cx="50" cy="49" rx="4" ry="3" fill="#3d2314"/>
      {eyes}
      {mouth}
    </svg>
    """


def render_jungle_arcade_scene(stage: int, fire_lit: bool = False):
    shirt_main, shirt_accent = get_rahul_shirt_colors()
    rahul_teddy = get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt=shirt_main, accent=shirt_accent, sad=(stage == 2))
    hala_teddy = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True, sad=(stage == 2))

    arcade_css = """
    <style>
      body { margin: 0; display: flex; justify-content: center; align-items: center; background: transparent; font-family: 'Courier New', monospace; overflow: hidden; }
      .cabinet { width: 100%; max-width: 450px; height: 265px; border-radius: 18px; border: 4px solid #ec4899; position: relative; overflow: hidden; box-shadow: 0 0 22px rgba(236, 72, 153, 0.3); display: flex; flex-direction: column; align-items: center; justify-content: space-between; padding: 10px 0 12px 0; box-sizing: border-box; }
      .topbar { width: 92%; display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; color: #fef08a; text-shadow: 1px 1px 0 #000; z-index: 5; }
      .ground { position: absolute; bottom: 0; width: 100%; height: 36px; background: #1b4332; border-top: 3px solid #40916c; z-index: 1; }
      @keyframes bounce { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-6px); } }
      @keyframes shake { 0%, 100% { transform: translateX(0); } 25% { transform: translateX(-4px); } 75% { transform: translateX(4px); } }
      @keyframes floatUp { 0% { transform: translateY(10px) scale(0.7); opacity: 0; } 30% { opacity: 1; } 100% { transform: translateY(-110px) scale(1.25); opacity: 0; } }
      @keyframes flicker { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.14); } }
      .heart { position: absolute; font-size: 18px; animation: floatUp 2.6s infinite ease-in; z-index: 6; }
      .bubble { background: white; color: #111827; padding: 4px 8px; border-radius: 10px; font-size: 10px; font-weight: 700; border: 2px solid #111827; margin-bottom: -4px; }
    </style>
    """
    trees_bg = """
    <div style="position:absolute; top:26px; left:6px; font-size:38px; opacity:0.85;">🌴</div>
    <div style="position:absolute; top:32px; right:8px; font-size:40px; opacity:0.85;">🌴</div>
    <div style="position:absolute; bottom:26px; left:18px; font-size:26px; z-index:2;">🌿</div>
    <div style="position:absolute; bottom:26px; right:18px; font-size:26px; z-index:2;">🌿</div>
    """

    if stage == 1:
        bg = "linear-gradient(180deg, #1b4332 0%, #2d6a4f 70%, #1b4332 100%)"
        center = f'<div style="z-index:4; display:flex; align-items:flex-end; gap:18px; animation: bounce 1.8s infinite;"><div style="display:flex; flex-direction:column; align-items:center;"><div class="bubble">Where are we?! 🧭❓</div>{rahul_teddy}</div><div style="display:flex; flex-direction:column; align-items:center;"><div class="bubble">Did you lose the path?! 🌴</div>{hala_teddy}</div></div>'
        banner = "STAGE 1: LOST IN THE JUNGLE!"
    elif stage == 2:
        bg = "linear-gradient(180deg, #831843 0%, #500724 80%)"
        center = f'<div style="z-index:4; display:flex; align-items:flex-end; gap:10px; animation: shake 0.6s infinite;"><div style="display:flex; flex-direction:column; align-items:center;"><div class="bubble" style="background:#fef08a;">Left was RIGHT! 💢</div>{rahul_teddy}</div><div style="font-size:28px; margin-bottom:54px;">⚡</div><div style="display:flex; flex-direction:column; align-items:center;"><div class="bubble" style="background:#fbcfe8;">You held it upside down! 😤</div>{hala_teddy}</div></div>'
        banner = "STAGE 2: CUTE ARGUMENT IN PROGRESS!"
    elif stage == 3:
        bg = "linear-gradient(180deg, #500724 0%, #1b4332 85%)"
        fire_html = '<div style="font-size:38px; animation: flicker 0.7s infinite; margin-bottom:8px;">🔥</div>' if fire_lit else '<div style="font-size:26px; margin-bottom:16px;">🔦❓</div>'
        center = f'<div style="z-index:4; display:flex; align-items:flex-end; gap:4px; animation: bounce 2s infinite;"><div>{rahul_teddy}</div>{fire_html}<div>{hala_teddy}</div></div>'
        banner = "STAGE 3: CO-OP SURVIVAL MODE!"
    elif stage == 4:
        bg = "linear-gradient(180deg, #831843 0%, #be185d 75%, #1b4332 100%)"
        center = f'<div style="position:absolute; top:38px; color:#fbcfe8; font-size:12px; font-weight:700;">✨ Under the Jungle Stars ✨</div><div style="z-index:4; display:flex; align-items:flex-end; animation: bounce 2s infinite;"><div style="margin-right:-14px;">{rahul_teddy}</div><div style="font-size:34px; animation: flicker 0.8s infinite; z-index:5;">🔥</div><div style="margin-left:-14px;">{hala_teddy}</div></div>'
        banner = "STAGE 4: CAMPFIRE PEACE & LOVE"
    else:
        bg = "linear-gradient(135deg, #ff4d79 0%, #ec4899 50%, #2d6a4f 100%)"
        hearts = "".join(f'<div class="heart" style="left:{10 + i*14}%; bottom:24px; animation-delay:{i*0.35}s;">{"💖" if i%2==0 else "❤️"}</div>' for i in range(6))
        center = f'{hearts}<div style="z-index:5; background:rgba(0,0,0,0.55); color:#fef08a; padding:4px 12px; border-radius:10px; font-size:13px; font-weight:700; margin-top:4px;">🏆 SURVIVED & FELL IN LOVE! 🏆</div><div style="z-index:4; display:flex; align-items:flex-end; animation: bounce 1.2s infinite;"><div style="margin-right:-24px; z-index:3;">{rahul_teddy}</div><div style="margin-left:-24px;">{hala_teddy}</div></div>'
        banner = "HIGH SCORE: INFINITE LOVE!"

    html = f"""{arcade_css}<div class="cabinet" style="background: {bg};"><div class="topbar"><span>P1: {GIRLFRIEND_NAME.upper()}</span><span>{banner}</span><span>P2: {YOUR_NAME.upper()}</span></div>{trees_bg}{center}<div class="ground"></div></div>"""
    components.html(html, height=275)


def render_story_surprise_animation():
    shirt_main, shirt_accent = get_rahul_shirt_colors()
    rahul_teddy = get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt=shirt_main, accent=shirt_accent)
    hala_teddy = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True)
    stars_html = "".join(f'<div style="position:absolute; top:{10 + (i*19)%60}px; left:{8 + i*11}%; font-size:14px; animation: twinkle {1.4 + (i%3)*0.5}s infinite;">🌸</div>' for i in range(8))
    hearts_html = "".join(f'<div class="heart" style="left:{15 + i*14}%; bottom:10px; animation-delay:{i*0.45}s;">{"💖" if i%2==0 else "💗"}</div>' for i in range(6))

    html = f"""
    <style>
      body {{ margin: 0; display: flex; justify-content: center; align-items: center; background: transparent; font-family: 'Quicksand', sans-serif; overflow: hidden; }}
      .stage {{ width: 100%; max-width: 440px; height: 250px; border-radius: 22px; position: relative; overflow: hidden; background: linear-gradient(180deg, #ffd6e0 0%, #ff8fa3 100%); box-shadow: 0 10px 28px rgba(255, 92, 138, 0.25); display: flex; flex-direction: column; align-items: center; justify-content: center; }}
      @keyframes floatUp {{ 0% {{ transform: translateY(20px) scale(0.7); opacity: 0; }} 30% {{ opacity: 1; }} 100% {{ transform: translateY(-130px) scale(1.25); opacity: 0; }} }}
      @keyframes twinkle {{ 0%, 100% {{ opacity: 0.3; transform: scale(0.8); }} 50% {{ opacity: 1; transform: scale(1.25); }} }}
      @keyframes gentleBounce {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-7px); }} }}
      .heart {{ position: absolute; font-size: 20px; animation: floatUp 3s infinite ease-in; pointer-events: none; }}
    </style>
    <div class="stage">{stars_html}{hearts_html}<div style="position:absolute; top:14px; right:24px; font-size:32px;">🎀</div><div style="position:absolute; top:18px; color:#831843; font-weight:800; font-size:14px;">Sending Endless Smiles to {GIRLFRIEND_NAME} 🌸</div><div style="display:flex; align-items:center; animation: gentleBounce 1.8s infinite; margin-top:26px;"><div style="margin-right:-24px; z-index:2;">{rahul_teddy}</div><div style="font-size:26px; z-index:3; margin:0 -8px;">💌</div><div style="margin-left:-24px;">{hala_teddy}</div></div><div style="color:#831843; font-weight:800; font-size:13px;">You mean the world to me, {GIRLFRIEND_NICKNAME} 💖</div></div>
    """
    components.html(html, height=260)


def render_hug_animation(hug_id: str):
    shirt_main, shirt_accent = get_rahul_shirt_colors()
    common_css = """
    <style>
      body { margin: 0; display: flex; justify-content: center; align-items: center; background: transparent; font-family: 'Quicksand', sans-serif; overflow: hidden; }
      .stage { width: 100%; max-width: 440px; height: 250px; border-radius: 22px; position: relative; overflow: hidden; box-shadow: 0 10px 25px rgba(255, 92, 138, 0.18); display: flex; flex-direction: column; align-items: center; justify-content: center; }
      @keyframes floatUp { 0% { transform: translateY(20px) scale(0.7); opacity: 0; } 30% { opacity: 1; } 100% { transform: translateY(-130px) scale(1.25); opacity: 0; } }
      @keyframes openArms { 0%, 100% { transform: scale(1) rotate(0deg); } 50% { transform: scale(1.08) rotate(-2deg); } }
      @keyframes gentleBounce { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-7px); } }
      @keyframes squeezePulse { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.09); } }
      @keyframes runLeft { 0% { transform: translateX(-85px); } 100% { transform: translateX(-14px); } }
      @keyframes runRight { 0% { transform: translateX(85px); } 100% { transform: translateX(14px); } }
      @keyframes approachKiss { 0% { transform: translateX(-60px); } 60% { transform: translateX(-12px); } 80% { transform: translateX(-8px) rotate(6deg); } 100% { transform: translateX(-12px) rotate(0deg); } }
      @keyframes kissPop { 0%, 50% { opacity: 0; transform: scale(0.3); } 75% { opacity: 1; transform: scale(1.3); } 100% { opacity: 0; transform: scale(1.6) translateY(-18px); } }
      @keyframes rainFall { 0% { transform: translateY(-30px); opacity: 0.9; } 100% { transform: translateY(260px); opacity: 0; } }
      @keyframes twinkle { 0%, 100% { opacity: 0.3; transform: scale(0.8); } 50% { opacity: 1; transform: scale(1.2); } }
      .heart { position: absolute; font-size: 20px; animation: floatUp 3s infinite ease-in; pointer-events: none; }
      .raindrop { position: absolute; width: 3px; height: 16px; background: #74b9ff; border-radius: 4px; animation: rainFall 1.1s linear infinite; }
    </style>
    """
    rahul_teddy = get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt=shirt_main, accent=shirt_accent)
    hala_teddy = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True)
    hearts_html = "".join(f'<div class="heart" style="left:{10 + i*12}%; bottom:10px; animation-delay:{i*0.4}s;">{"💗" if i%2==0 else "💖"}</div>' for i in range(8))

    if hug_id == "miss_you":
        html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffc2d1);">{hearts_html}<div style="animation: openArms 1.8s infinite ease-in-out;"><svg viewBox="0 0 130 120" width="150" height="140"><circle cx="43" cy="28" r="11" fill="#c68b59"/><circle cx="43" cy="28" r="6" fill="#f3d5b5"/><circle cx="87" cy="28" r="11" fill="#c68b59"/><circle cx="87" cy="28" r="6" fill="#f3d5b5"/><ellipse cx="20" cy="70" rx="18" ry="9" transform="rotate(-22 20 70)" fill="#c68b59"/><ellipse cx="110" cy="70" rx="18" ry="9" transform="rotate(22 110 70)" fill="#c68b59"/><ellipse cx="65" cy="84" rx="23" ry="24" fill="{shirt_main}"/><ellipse cx="51" cy="105" rx="9" ry="6" fill="#c68b59"/><ellipse cx="79" cy="105" rx="9" ry="6" fill="#c68b59"/><circle cx="65" cy="46" r="25" fill="#c68b59"/><ellipse cx="65" cy="53" rx="12" ry="9" fill="#f3d5b5"/><circle cx="48" cy="52" r="4.5" fill="#ff8fa3" opacity="0.65"/><circle cx="82" cy="52" r="4.5" fill="#ff8fa3" opacity="0.65"/><ellipse cx="65" cy="49" rx="4" ry="3" fill="#3d2314"/><circle cx="55" cy="45" r="3.5" fill="#2d1a10"/><circle cx="75" cy="45" r="3.5" fill="#2d1a10"/><path d="M60 55 Q65 60 70 55" stroke="#3d2314" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg></div><div style="color:#800f2f; font-weight:700; font-size:14px;">Arms wide open for you, {GIRLFRIEND_NAME} 🤗</div></div>"""
        components.html(html, height=260)
    elif hug_id == "never_ending":
        html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #fff0f3, #ffccd5);">{hearts_html}<div id="timer" style="position:absolute; top:12px; background:#ff4d79; color:white; padding:4px 14px; border-radius:20px; font-weight:700; font-size:13px;">Hugging for: 00:00 ♾️</div><div style="display:flex; align-items:center; animation: squeezePulse 1.5s infinite ease-in-out; margin-top:16px;"><div style="margin-right:-28px; z-index:2;">{rahul_teddy}</div><div style="margin-left:-28px;">{hala_teddy}</div></div><button id="runawayBtn" style="position:absolute; bottom:12px; padding:6px 14px; border-radius:14px; border:none; background:#fff; color:#ff4d79; font-weight:700; cursor:pointer; box-shadow:0 3px 8px rgba(0,0,0,0.12);">Release Hug ❌</button></div><script>let sec=0;setInterval(()=>{{sec++;let m=String(Math.floor(sec/60)).padStart(2,'0');let s=String(sec%60).padStart(2,'0');document.getElementById('timer').innerText=`Hugging for: ${{m}}:${{s}} ♾️`;}},1000);const btn=document.getElementById('runawayBtn');function dodge(){{btn.style.left=(Math.random()*240+20)+'px';btn.style.top=(Math.random()*170+35)+'px';btn.style.bottom='auto';btn.innerText="Nice try! No escape 😜";}}btn.addEventListener('mouseover',dodge);btn.addEventListener('touchstart',(e)=>{{e.preventDefault();dodge();}});btn.addEventListener('click',dodge);</script>"""
        components.html(html, height=260)
    elif hug_id == "forehead_kiss":
        html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #fff5f8, #ffd6e0);">{hearts_html}<div style="display:flex; align-items:center; justify-content:center; margin-top:20px;"><div style="animation: approachKiss 3s infinite ease-in-out; margin-right:-24px; z-index:2;">{rahul_teddy}</div><div style="position:relative;"><div style="position:absolute; top:-8px; left:24px; font-size:24px; animation: kissPop 3s infinite;">💋✨</div>{hala_teddy}</div></div><div style="color:#800f2f; font-weight:700; font-size:14px;">*Mwah!* Soft forehead kiss 😘</div></div>"""
        components.html(html, height=260)
    elif hug_id == "tightest":
        power = st.session_state.squeeze_power
        if power >= 100:
            html = f"""{common_css}<div class="stage" style="background: radial-gradient(circle, #ffccd5, #ff758f);">{hearts_html}<div style="position:absolute; top:14px; font-size:24px;">💥❤️💖💗💥</div><div style="display:flex; align-items:center; animation: squeezePulse 0.7s infinite;"><div style="animation: runLeft 0.8s forwards; z-index:2;">{rahul_teddy}</div><div style="animation: runRight 0.8s forwards;">{hala_teddy}</div></div><div style="color:white; font-weight:700; font-size:15px;">MAXIMUM HUG POWER REACHED! ({power}%) 🥰</div></div>"""
        else:
            html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #fff0f3, #ffe5ec);"><div style="display:flex; align-items:center; justify-content:space-between; width:80%;"><div>{rahul_teddy}</div><div style="font-size:28px; animation: gentleBounce 1s infinite;">⚡💗⚡</div><div>{hala_teddy}</div></div><div style="color:#a4133c; font-weight:700; font-size:14px;">Tap "SQUEEZE HARDER!" below! ({power}%)</div></div>"""
        components.html(html, height=260)
    elif hug_id == "bad_day":
        if not st.session_state.umbrella_called:
            sad_hala = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True, sad=True)
            rain_html = "".join(f'<div class="raindrop" style="left:{5 + i*6}%; animation-delay:{(i%5)*0.22}s;"></div>' for i in range(16))
            html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #636e72, #b2bec3);">{rain_html}<div style="animation: gentleBounce 2s infinite;">{sad_hala}</div><div style="color:white; font-weight:700; font-size:14px;">It's raining... Call Rahul's teddy! 🌧️</div></div>"""
        else:
            html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffb3c6);">{hearts_html}<div style="font-size:44px; margin-bottom:-24px; z-index:3;">☂️</div><div style="display:flex; align-items:center; animation: gentleBounce 1.8s infinite;"><div style="margin-right:-24px; z-index:2;">{rahul_teddy}</div><div style="margin-left:-24px;">{hala_teddy}</div></div><div style="color:#800f2f; font-weight:700; font-size:14px;">Rain turned into pink hearts just for you 💕</div></div>"""
        components.html(html, height=260)
    elif hug_id == "surprise":
        if not st.session_state.gift_opened:
            html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #fff0f5, #ffd6e0);"><div style="font-size:88px; animation: squeezePulse 1.1s infinite;">🎁</div><div style="color:#c9184a; font-weight:700; font-size:15px;">Special Delivery for {GIRLFRIEND_NAME}! Click OPEN below ✨</div></div>"""
            components.html(html, height=260)
        else:
            html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffccd5); height:300px;">{hearts_html}<div style="display:flex; align-items:center; animation: gentleBounce 1.5s infinite; margin-top:-6px;"><div style="margin-right:-24px; z-index:2;">{rahul_teddy}</div><div style="margin-left:-24px;">{hala_teddy}</div></div><div style="position:relative; width:280px; height:64px; border-radius:14px; overflow:hidden; box-shadow:0 4px 12px rgba(0,0,0,0.15); margin-top:4px; background:white; display:flex; align-items:center; justify-content:center;"><div style="font-size:13px; font-weight:700; color:#c9184a; text-align:center; padding:6px;">🎟️ BONUS: 1 Million Free Hugs + Ice Cream Date! ❤️</div><canvas id="scratch" width="280" height="64" style="position:absolute; top:0; left:0; cursor:pointer;"></canvas></div></div><script>const canvas=document.getElementById('scratch');const ctx=canvas.getContext('2d');ctx.fillStyle='#ff758f';ctx.fillRect(0,0,280,64);ctx.fillStyle='#fff';ctx.font='bold 14px Quicksand,sans-serif';ctx.textAlign='center';ctx.fillText('✨ SCRATCH HERE FOR BONUS! ✨',140,37);let drawing=false;function scratchAt(x,y){{ctx.globalCompositeOperation='destination-out';ctx.beginPath();ctx.arc(x,y,16,0,Math.PI*2);ctx.fill();}}canvas.addEventListener('mousedown',()=>drawing=true);canvas.addEventListener('mouseup',()=>drawing=false);canvas.addEventListener('mousemove',(e)=>{{if(!drawing)return;const r=canvas.getBoundingClientRect();scratchAt(e.clientX-r.left,e.clientY-r.top);}});canvas.addEventListener('touchmove',(e)=>{{e.preventDefault();const r=canvas.getBoundingClientRect();const t=e.touches[0];scratchAt(t.clientX-r.left,t.clientY-r.top);}});</script>"""
            components.html(html, height=310)
    elif hug_id == "goodnight":
        sleep_rahul = get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt=shirt_main, accent=shirt_accent, sleeping=True)
        sleep_hala = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True, sleeping=True)
        stars_html = "".join(f'<div style="position:absolute; top:{12 + (i*17)%55}px; left:{10 + i*13}%; font-size:14px; animation: twinkle {1.5 + (i%3)*0.5}s infinite;">✨</div>' for i in range(7))
        html = f"""{common_css}<div class="stage" style="background: linear-gradient(180deg, #fbcfe8, #f472b6);">{stars_html}<div style="position:absolute; top:14px; right:24px; font-size:34px;">🌙</div><div style="position:absolute; top:38px; left:40px; color:#831843; font-weight:800; font-size:15px; animation: gentleBounce 2s infinite;">Zzz... 💕</div><div style="display:flex; align-items:center; margin-top:26px;"><div style="margin-right:-24px; z-index:2;">{sleep_rahul}</div><div style="margin-left:-24px;">{sleep_hala}</div></div><div style="width:210px; height:52px; margin-top:-42px; z-index:4; background:linear-gradient(90deg, #ec4899, #ff758f); border-radius:20px 20px 10px 10px; border-top:5px solid #ffe5ec; display:flex; align-items:center; justify-content:center; color:white; font-weight:700; font-size:12px;">Sweet Dreams, {GIRLFRIEND_NAME} 💤</div></div>"""
        components.html(html, height=260)
    elif hug_id == "secret_vip":
        html = f"""{common_css}<div class="stage" style="background: linear-gradient(135deg, #ff758f, #ec4899);">{hearts_html}<div style="position:absolute; top:10px; font-size:22px; color:white; font-weight:800;">👑 SECRET VIP HUG UNLOCKED 👑</div><div style="display:flex; align-items:center; animation: squeezePulse 1.4s infinite; margin-top:16px;"><div style="margin-right:-26px; z-index:2;">{rahul_teddy}</div><div style="margin-left:-26px;">{hala_teddy}</div></div><div style="color:white; font-weight:700; font-size:14px;">Forever & Always, {YOUR_NAME} + {GIRLFRIEND_NAME} 💍</div></div>"""
        components.html(html, height=260)


# ==============================================================================
# ARCADE GAME RUNNER: ARGUE IN JUNGLE
# ==============================================================================
def render_argue_in_jungle_arcade():
    stage = st.session_state.jungle_stage
    love = st.session_state.jungle_love
    hp = st.session_state.jungle_hp

    if st.button("← Exit Arcade to Scenarios"):
        st.session_state.selected_scenario = None
        reset_jungle_game()
        st.rerun()

    st.markdown("## 🕹️ Argue in Jungle")
    love_display = "999% MAX!!" if stage == 5 else f"{love}%"
    st.markdown(
        f"""
        <div class="arcade-hud">
            <div style="display:flex; justify-content:space-between; font-weight:700; font-size:0.95rem;">
                <span>❤️ LOVE METER: {love_display}</span>
                <span>🕹️ LEVEL {min(stage, 5)} / 5</span>
                <span>🏕️ SURVIVAL HP: {hp}%</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fire_lit = "fire" in st.session_state.jungle_survived_tasks or stage >= 4
    render_jungle_arcade_scene(stage, fire_lit=fire_lit)

    if stage == 1:
        st.markdown(f"""<div class="story-card"><b>🌴 LEVEL 1: Lost in the Wild!</b><br><br>{YOUR_NAME} promised {GIRLFRIEND_NAME} a "super easy 15-minute scenic jungle walk." Fast forward two hours: the trail is gone!<br><br><b>Choose your opening move, Player 1 ({GIRLFRIEND_NAME}):</b></div>""", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🗺️ 'Let me see that map, Rahul!'", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 2
                st.session_state.jungle_hp = 85
                st.session_state.jungle_log = f"{YOUR_NAME}: 'I swear the waterfall was right here five minutes ago!' 😅"
                st.rerun()
        with c2:
            if st.button("🦋 'Ooh look, shiny butterflies! Follow them!'", use_container_width=True):
                st.session_state.jungle_stage = 2
                st.session_state.jungle_hp = 85
                st.session_state.jungle_log = "You both followed the butterflies right into a giant bush. Now you're EVEN MORE lost! 😂"
                st.rerun()
    elif stage == 2:
        if st.session_state.jungle_log:
            st.info(st.session_state.jungle_log)
        st.markdown(f"""<div class="story-card"><b>⚡ LEVEL 2: The Great Jungle Argument!</b><br><br>{YOUR_NAME} keeps insisting he <i>"knows a shortcut."</i> Pick an arcade argue move:</div>""", unsafe_allow_html=True)
        a1, a2, a3 = st.columns(3)
        with a1:
            if st.button("😤 Blame Rahul's GPS", use_container_width=True):
                st.session_state.jungle_love = max(55, love - 10)
                st.session_state.jungle_argued = True
                st.session_state.jungle_log = f"💥 CRITICAL HIT! {YOUR_NAME}: 'Hey! My internal GPS works fine... usually!' 🙈"
                st.rerun()
        with a2:
            if st.button("🙄 Cross Arms & Glare", use_container_width=True):
                st.session_state.jungle_love = max(55, love - 10)
                st.session_state.jungle_argued = True
                st.session_state.jungle_log = f"⚡ {YOUR_NAME}: 'Okay okay, don't give me that cute angry face!' 🥺"
                st.rerun()
        with a3:
            if st.button("🤭 Try Not to Laugh", use_container_width=True):
                st.session_state.jungle_love = min(90, love + 5)
                st.session_state.jungle_argued = True
                st.session_state.jungle_log = f"💕 {YOUR_NAME} caught your tiny smile: 'AHA! You're not even really mad!' 😜"
                st.rerun()
        if st.session_state.jungle_argued:
            if st.button("🌑 Wait... the sun is setting! Continue →", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 3
                st.session_state.jungle_hp = 60
                st.session_state.jungle_log = "🌙 Dusk falls over the jungle! Time to team up!"
                st.rerun()
    elif stage == 3:
        if st.session_state.jungle_log:
            st.warning(st.session_state.jungle_log)
        done_count = len(st.session_state.jungle_survived_tasks)
        st.markdown(f"""<div class="story-card"><b>🏕️ LEVEL 3: Survive the Jungle Together! ({done_count}/2 Tasks Done)</b><br><br>Complete <b>any 2 survival moves</b> together:</div>""", unsafe_allow_html=True)
        s1, s2, s3 = st.columns(3)
        with s1:
            done_fire = "fire" in st.session_state.jungle_survived_tasks
            if st.button("🔥 Campfire ✅" if done_fire else "🔥 Build Campfire", disabled=done_fire, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("fire")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = "🔥 Crackling fire lit!"
                st.rerun()
        with s2:
            done_snack = "snack" in st.session_state.jungle_survived_tasks
            if st.button("🍌 Snacks ✅" if done_snack else "🍌 Share Snacks", disabled=done_snack, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("snack")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = f"🍌 {YOUR_NAME} gave you the bigger half!"
                st.rerun()
        with s3:
            done_leaf = "leaf" in st.session_state.jungle_survived_tasks
            if st.button("🌿 Shelter ✅" if done_leaf else "🌿 Cozy Shelter", disabled=done_leaf, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("leaf")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = "🌿 Cozy leaf hut built!"
                st.rerun()
        if len(st.session_state.jungle_survived_tasks) >= 2:
            if st.button("✨ Night Survived! Sit by the Campfire →", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 4
                st.session_state.jungle_hp = 100
                st.session_state.jungle_log = ""
                st.rerun()
    elif stage == 4:
        st.markdown(f"""<div class="story-card"><b>🔥 LEVEL 4: Warm Fire, Quiet Stars & One Confession</b><br><br>{YOUR_NAME} whispers: <i>"Okay fine... you were right the whole time, {GIRLFRIEND_NAME}. Even getting lost in a jungle feels like magic as long as it's with you."</i> ❤️</div>""", unsafe_allow_html=True)
        f1, f2 = st.columns(2)
        with f1:
            if st.button("🥊 Playfully Punch Arm & Hug Him", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 5
                st.session_state.jungle_love = 999
                st.session_state.completed_stories.add("argue_in_jungle")
                st.balloons()
                st.rerun()
        with f2:
            if st.button("🔥 Pull Him Closer Under the Stars", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 5
                st.session_state.jungle_love = 999
                st.session_state.completed_stories.add("argue_in_jungle")
                st.balloons()
                st.rerun()
    elif stage == 5:
        st.markdown(f"""<div class="hug-msg-box"><h3 style="margin-top:0;">🏆 ARCADE GAME CLEARED: LOVE WINS! 🏆</h3><b>Final Score:</b> {GIRLFRIEND_NAME} + {YOUR_NAME} = <b>Infinite Love!</b> ❤️🌴</div>""", unsafe_allow_html=True)
        v1, v2 = st.columns(2)
        with v1:
            if st.button("🔄 Play Arcade Again", use_container_width=True):
                reset_jungle_game()
                st.rerun()
        with v2:
            if st.button(f"🏆 Tell {YOUR_NAME} I Beat the Game!", use_container_width=True, type="primary"):
                st.balloons()
                st.success(f"Screenshot this victory screen and send it to {YOUR_NAME} to claim your real-life victory hug! 🤗💗")


# ==============================================================================
# HUG DATA DEFINITIONS
# ==============================================================================
HUGS = {
    "miss_you": {
        "title": "🥺 I Miss You Hug",
        "subtitle": f"When {YOUR_NAME} is missing {GIRLFRIEND_NAME} terribly",
        "message": f'"Close your eyes, {GIRLFRIEND_NAME}. Imagine I\'m holding you really tight right now. I miss you, {GIRLFRIEND_NICKNAME}."',
    },
    "never_ending": {
        "title": "🧸 The Never-Ending Hug",
        "subtitle": "When you don't want to let her go",
        "message": '"Warning! This hug has no release button. You\'re stuck with me!"',
    },
    "forehead_kiss": {
        "title": "😘 The Forehead Kiss Hug",
        "subtitle": "A gentle, comforting hug",
        "message": '"You\'re safe, you\'re loved, and you never have to face everything alone."',
    },
    "tightest": {
        "title": "🥰 The Tightest Hug",
        "subtitle": "When she needs extra love",
        "message": '"If I could squeeze all my love into one hug, you wouldn\'t be able to escape!"',
    },
    "bad_day": {
        "title": "🌧️ The Bad Day Hug",
        "subtitle": "When she's sad or having a difficult day",
        "message": '"Forget everything for a moment. You don\'t have to be strong all the time. Come here, my girl."',
    },
    "surprise": {
        "title": "❤️ The Surprise Hug",
        "subtitle": "An unexpected romantic surprise",
        "message": f'"Surprise! Someone secretly ordered 1 million hugs for you. Sender: {YOUR_NAME}."',
    },
    "goodnight": {
        "title": "🌙 The Goodnight Hug",
        "subtitle": "Before she goes to sleep",
        "message": f'"One last hug before you sleep. Sweet dreams, my {GIRLFRIEND_NAME}."',
    },
}


# ==============================================================================
# SIDEBAR (TEDDY DRESS-UP & STATS)
# ==============================================================================
with st.sidebar:
    st.header("🧸 Hugs Teddy Dress-Up")
    st.session_state.teddy_outfit = st.radio(
        f"Dress {YOUR_NAME}'s Hug Teddy:",
        ["Rahul's Hoodie", "Cozy Pajamas", "Classic Teddy"],
    )
    st.divider()
    st.metric("💗 Total Hugs Claimed", st.session_state.total_hugs)
    st.metric("✨ Unique Hugs Explored", f"{len(st.session_state.unlocked_hugs)} / 7")
    st.metric("📖 Scenarios Completed", f"{len(st.session_state.completed_stories)} / {len(SCENARIOS)}")
    st.metric("🥂 2027 Toasts Shared", st.session_state.ny_toast_count)


# ==============================================================================
# TOP HEADER + TIME-AWARE GREETING
# ==============================================================================
hour = get_rahul_hour()
if 5 <= hour < 12:
    time_msg = f"Good morning, sunshine {GIRLFRIEND_NAME}! ☀️"
elif 12 <= hour < 17:
    time_msg = f"Happy afternoon, {GIRLFRIEND_NICKNAME}! Hope you're smiling 💕"
elif 17 <= hour < 22:
    time_msg = f"Good evening, {GIRLFRIEND_NAME}! Time to celebrate & unwind 🌆"
else:
    time_msg = f"Late night thoughts, {GIRLFRIEND_NICKNAME}? Come celebrate or grab a Goodnight Hug 🌙"

st.markdown(
    f"""
    <div class="hero-box">
        <h1 style="margin-bottom:4px;">💗 {GIRLFRIEND_NAME}'s Hug Collection &amp; 2027 New Year</h1>
        <p style="margin:0; font-weight:700;">{time_msg}</p>
        <div style="margin-top:10px;">
            <span class="badge-pill">🤗 Hugs Claimed: {st.session_state.total_hugs}</span>
            <span class="badge-pill">🧸 Explored: {len(st.session_state.unlocked_hugs)}/7</span>
            <span class="badge-pill">🎆 2027 Toasts: {st.session_state.ny_toast_count}</span>
            <span class="badge-pill">📖 Scenarios: {len(st.session_state.completed_stories)}/{len(SCENARIOS)}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# MAIN NAVIGATION BAR (5 BRIGHT PINK BUTTONS)
# ==============================================================================
nav1, nav2, nav3, nav4, nav5 = st.columns(5)
with nav1:
    if st.button("HUGS 🤗", use_container_width=True, type="primary" if st.session_state.active_view == "menu" else "secondary"):
        st.session_state.active_view = "menu"
        st.session_state.selected_hug = None
        st.session_state.selected_scenario = None
        st.rerun()
with nav2:
    if st.button("🎉 2027 New Year", use_container_width=True, type="primary" if st.session_state.active_view == "new_year" else "secondary"):
        st.session_state.active_view = "new_year"
        st.session_state.selected_hug = None
        st.session_state.selected_scenario = None
        st.rerun()
with nav3:
    if st.button("📖 Stories & Games", use_container_width=True, type="primary" if st.session_state.active_view == "stories" else "secondary"):
        st.session_state.active_view = "stories"
        st.session_state.selected_scenario = None
        st.rerun()
with nav4:
    if st.button("🔒 Secret VIP Hug", use_container_width=True, type="primary" if st.session_state.active_view == "quiz" else "secondary"):
        st.session_state.active_view = "quiz"
        st.rerun()
with nav5:
    if st.button("🎟️ Hug Vouchers", use_container_width=True, type="primary" if st.session_state.active_view == "vouchers" else "secondary"):
        st.session_state.active_view = "vouchers"
        st.rerun()


# ==============================================================================
# VIEW 0: 🎉 NEW YEAR 2027 CELEBRATION TAB (ALL PINK, HIGHLY INTERACTIVE!)
# ==============================================================================
if st.session_state.active_view == "new_year":
    ny_tab1, ny_tab2, ny_tab3, ny_tab4 = st.tabs([
        "🎀 Countdown & Midnight Date",
        "✨ Game 1: Catch 2027 Sparks",
        "🌀 Game 2: Time-Portal Rescue",
        "🏮 Wishes, Envelopes & 2026 Wrapped",
    ])

    # --------------------------------------------------------------------------
    # SUB-TAB 1: CUTE CLICKABLE COUNTDOWN + POSE-CHANGING DATE + BALWAH'S PARTY
    # --------------------------------------------------------------------------
    with ny_tab1:
        c_head, c_mode = st.columns([2.2, 1.8])
        with c_head:
            st.subheader(f"🎀 {YOUR_NAME} & {GIRLFRIEND_NAME}'s Pink New Year Celebration")
            st.caption("Two clocks, one heart — click the countdown cards below for sweet surprise notes!")
        with c_mode:
            st.session_state.ny_preview_mode = st.selectbox(
                "Countdown Mode (preview midnight anytime!):",
                ["Live Real-Time 🕰️", "Preview: Rahul in 2027 🚀", "Preview: Midnight Fireworks 🎆"],
                index=["Live Real-Time 🕰️", "Preview: Rahul in 2027 🚀", "Preview: Midnight Fireworks 🎆"].index(
                    st.session_state.ny_preview_mode
                ),
            )

        render_dual_countdown(st.session_state.ny_preview_mode)

        col_stage, col_party = st.columns([1.3, 1.05])

        with col_stage:
            render_new_year_date_stage(st.session_state.ny_last_action, st.session_state.ny_toast_count)

            # Interactive Multi-Outcome Romantic Date Conversations!
            st.markdown(
                f"""
                <div class="party-card" style="margin-top:10px;">
                    <h4 style="margin:0 0 6px 0; color:#be185d;">💬 Interactive Midnight Date Moments</h4>
                    <p style="margin:0; font-size:0.93rem;">Pick what happens next on your date—watch {YOUR_NAME} &amp; {GIRLFRIEND_NAME} change poses &amp; expressions!</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            d1, d2, d3, d4 = st.columns(4)
            with d1:
                if st.button("🤗 Tight Midnight Hug", use_container_width=True):
                    st.session_state.ny_last_action = "hug"
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 12)
                    st.session_state.ny_hala_mood_reply = (
                        f"💖 **{GIRLFRIEND_NAME}'s Reaction:** She melts right into your arms, blushing pink: *'Okay, I never want to let go of this hug!'* 🥰"
                    )
                    st.rerun()
            with d2:
                if st.button("🎶 Dance Under Stars", use_container_width=True):
                    st.session_state.ny_last_action = "song"
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 10)
                    st.session_state.ny_hala_mood_reply = (
                        f"🎶 **{GIRLFRIEND_NAME}'s Reaction:** Smiling shyly while swaying with you: *'This is literally my favorite song now!'* 💗"
                    )
                    st.rerun()
            with d3:
                if st.button("🎁 Open Secret Gift", use_container_width=True):
                    st.session_state.ny_last_action = "gift"
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 12)
                    st.session_state.ny_hala_mood_reply = (
                        f"🎁 **{GIRLFRIEND_NAME}'s Reaction:** Eyes sparkling wide! *'Wait—is this a voucher for unlimited dates + 100 kisses?! YES!!'* 😍"
                    )
                    st.balloons()
                    st.rerun()
            with d4:
                if st.button("🤫 Whisper Promise", use_container_width=True):
                    st.session_state.ny_last_action = "whisper"
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 12)
                    st.session_state.ny_hala_mood_reply = (
                        f"💘 **{YOUR_NAME} whispered:** *'In 2027, my favorite place to be will still be right beside you.'* — **{GIRLFRIEND_NAME}** blushed bright pink! 🌹"
                    )
                    st.rerun()

            if st.session_state.ny_hala_mood_reply:
                st.markdown(
                    f'<div class="hug-msg-box">{st.session_state.ny_hala_mood_reply}</div>',
                    unsafe_allow_html=True,
                )

        with col_party:
            st.markdown(
                f"""
                <div class="party-card" style="margin-top:0;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <h3 style="margin:0; color:#be185d;">🎀 {GIRLFRIEND_NICKNAME}'s Interactive Party</h3>
                        <span class="badge-pill">🥂 Toasts: {st.session_state.ny_toast_count}</span>
                    </div>
                    <div style="margin-top:10px; background:#ffffff; border:2px solid #f472b6; border-radius:14px; padding:12px; font-weight:700; color:#831843;">
                        {st.session_state.ny_reaction_msg}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.caption(f"💖 Romantic Date Happiness Meter: {min(st.session_state.ny_date_love, 100)}%")
            st.progress(min(st.session_state.ny_date_love, 100) / 100)

            b1, b2 = st.columns(2)
            with b1:
                if st.button("☕ Clink Hot Chocolate!", use_container_width=True, type="primary"):
                    st.session_state.ny_toast_count += 1
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 10)
                    st.session_state.ny_last_action = "toast"
                    st.session_state.ny_reaction_msg = (
                        f"☕🍫 CLINK! Extra-marshmallow Hot Chocolate cheers to 2027 with {GIRLFRIEND_NICKNAME}! (Toast #{st.session_state.ny_toast_count})"
                    )
                    st.balloons()
                    st.rerun()
                if st.button("🌯 Serve Shawarma!", use_container_width=True):
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 8)
                    st.session_state.ny_last_action = "shawarma"
                    st.session_state.ny_reaction_msg = (
                        f"🌯🔥 Midnight Shawarma feast unlocked! Extra garlic sauce, zero sharing... okay fine, {YOUR_NAME} gets one tiny bite! 😋"
                    )
                    st.rerun()
            with b2:
                if st.button("🍋 Lemon Flavour Chips!", use_container_width=True):
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 8)
                    st.session_state.ny_last_action = "chips"
                    st.session_state.ny_reaction_msg = (
                        f"🍋✨ CRUNCH! Nobody loves Lemon Flavour Chips like {GIRLFRIEND_NICKNAME}—and nobody loves {GIRLFRIEND_NICKNAME} like {YOUR_NAME}!"
                    )
                    st.rerun()
                if st.button("😘 Kiss Balwah's Forehead", use_container_width=True):
                    st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 10)
                    st.session_state.ny_last_action = "kiss"
                    st.session_state.ny_reaction_msg = (
                        f"💋💖 *Mwah!* One warm New Year forehead kiss for {GIRLFRIEND_NICKNAME}—more waiting in real life!"
                    )
                    st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)
            play_optional_audio("new_year", show_placeholder=True)

    # --------------------------------------------------------------------------
    # SUB-TAB 2: GAME 1 — CATCH THE 2027 SPARKS (CLEAR PINK SNACK BADGES)
    # --------------------------------------------------------------------------
    with ny_tab2:
        st.subheader(f"✨ Catch the 2027 Sparks! — Starring {YOUR_NAME} & {GIRLFRIEND_NAME}")
        st.write(
            f"Move **{YOUR_NAME}** & **{GIRLFRIEND_NAME}** left and right (drag/hover with mouse or finger, use arrow keys, or tap the buttons) "
            f"to catch **🌯 Shawarma**, **🍋 Lemon Chips**, **☕ Hot Choco**, **💖 Hearts**, and **✨ 2027 Sparks**! "
            f"Reach **2027 points** for the Pink New Year Fireworks!"
        )
        render_catch_2027_sparks_game()

    # --------------------------------------------------------------------------
    # SUB-TAB 3: GAME 2 — TIME-PORTAL RESCUE (INTERACTIVE PINK ARCADE)
    # --------------------------------------------------------------------------
    with ny_tab3:
        c_t1, c_t2 = st.columns([3, 1])
        with c_t1:
            st.subheader("🌀 Time-Portal Rescue: 2027 Midnight Dash!")
            st.caption(f"Help {YOUR_NAME} stay awake across the 2h 30m time gap until {GIRLFRIEND_NAME} enters 2027!")
        with c_t2:
            if st.button("🔄 Restart Portal Game", use_container_width=True):
                reset_portal_game()
                st.rerun()

        render_time_portal_game()

    # --------------------------------------------------------------------------
    # SUB-TAB 4: ENVELOPES, SKY LANTERNS & 2026 WRAPPED
    # --------------------------------------------------------------------------
    with ny_tab4:
        col_env, col_sky = st.columns([1, 1.15])

        with col_env:
            st.subheader("💌 Open-When Midnight Envelopes")
            envelopes = {
                "env1": (
                    "✉️ Envelope 1: Before Midnight Hits",
                    f"Dear {GIRLFRIEND_NICKNAME}, before 2026 ends, thank you for every laugh, every voice note, and every cozy moment you gave me this year. You made 2026 unforgettable just by being in my life. — {YOUR_NAME} ❤️",
                ),
                "env2": (
                    "🚀 Envelope 2: When Rahul Time Hits 2027",
                    f"Breaking news from 2027!! I just arrived in the new year first, looked around, and checked my heart: yep, I'm still completely crazy about {GIRLFRIEND_NAME}. Hurry up and join me in 2.5 hours! 😘✨",
                ),
                "env3": (
                    "🎆 Envelope 3: When Hala Time Hits 2027!",
                    f"HAPPY NEW YEAR 2027, MY {GIRLFRIEND_NAME.upper()}! 🥂🎆<br><br>"
                    f"سنة جديدة سعيدة يا أحلى هلا! ❤️<br>"
                    f"May this year bring us closer than ever, with real hugs instead of screens, endless hot chocolate dates, lemon chips, shawarma nights, and infinite happiness together. Forever yours, {YOUR_NAME} 💍💗",
                ),
            }
            for ek, (etitle, emsg) in envelopes.items():
                opened = ek in st.session_state.ny_envelopes_opened
                if st.button(f"{'📖 ' if opened else '🔒 '}{etitle}", key=f"btn_{ek}", use_container_width=True):
                    if opened:
                        st.session_state.ny_envelopes_opened.remove(ek)
                    else:
                        st.session_state.ny_envelopes_opened.add(ek)
                        if ek == "env3":
                            st.balloons()
                    st.rerun()
                if opened:
                    st.markdown(f'<div class="hug-msg-box">{emsg}</div>', unsafe_allow_html=True)

            st.markdown("---")
            st.subheader("✨ Our 2026 Wrapped")
            wrapped_cards = [
                ("🏆 Best Plot Twist of 2026", f"Falling deeper for {GIRLFRIEND_NAME} every single day."),
                ("🍋 Official Snack Power Couple", "Lemon Flavour Chips + Extra-Garlic Shawarma + Steaming Hot Chocolate = Peak Date Energy."),
                ("🕰️ Longest Time-Travel Feat", f"{YOUR_NAME} happily waiting till 2:30 AM Rahul Time just to celebrate midnight with {GIRLFRIEND_NICKNAME}."),
                ("🎯 #1 Goal for 2027", "Turning every single virtual hug in this app into a real, tight, zero-escape hug! 🤗❤️"),
            ]
            idx = st.session_state.ny_wrapped_idx % len(wrapped_cards)
            w_title, w_body = wrapped_cards[idx]
            st.markdown(
                f"""
                <div class="party-card" style="text-align:center;">
                    <div style="font-size:0.84rem; font-weight:700; color:#9d174d;">Card {idx + 1} of {len(wrapped_cards)}</div>
                    <h4 style="color:#be185d; margin:6px 0;">{w_title}</h4>
                    <p style="margin:0; font-size:1rem; font-weight:600;">{w_body}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            w1, w2 = st.columns(2)
            with w1:
                if st.button("← Previous Card", use_container_width=True):
                    st.session_state.ny_wrapped_idx = (idx - 1) % len(wrapped_cards)
                    st.rerun()
            with w2:
                if st.button("Next Wrapped Card →", use_container_width=True, type="primary"):
                    st.session_state.ny_wrapped_idx = (idx + 1) % len(wrapped_cards)
                    st.rerun()

        with col_sky:
            st.subheader("🏮 2027 Shared Wishing Sky")
            st.caption("Write a wish for 2027 (or pick a quick one) and watch your lantern float up with Rahul & Hala!")
            render_sky_lanterns(st.session_state.ny_wishes)

            wish_input = st.text_input(f"Type your 2027 wish here, {GIRLFRIEND_NICKNAME}:", placeholder="e.g., Hot chocolate & hugs with Rahul soon! ❤️")
            wl1, wl2 = st.columns(2)
            with wl1:
                if st.button("🏮 Release Custom Lantern", use_container_width=True, type="primary"):
                    if wish_input.strip():
                        st.session_state.ny_wishes.append(wish_input.strip()[:45])
                        st.balloons()
                        st.rerun()
            with wl2:
                if st.button("✨ Release Surprise Wish!", use_container_width=True):
                    presets = [
                        "Endless lemon chips & cuddles 🍋❤️",
                        "Shawarma & Hot Chocolate date! 🌯☕",
                        "Never-ending hug in 2027! 🤗",
                        f"{YOUR_NAME} + {GIRLFRIEND_NAME} forever 💖",
                    ]
                    st.session_state.ny_wishes.append(random.choice(presets))
                    st.rerun()


# ==============================================================================
# VIEW 1: HUG COLLECTION MENU
# ==============================================================================
elif st.session_state.active_view == "menu":
    st.subheader(f"💭 How is {GIRLFRIEND_NAME}'s heart feeling right now?")
    mood_choice = st.radio(
        "Pick your mood for a recommendation:",
        ["Just browsing 💕", "Missing Rahul 🥺", "Had a rough day 🌧️", "Need extra love 🥰", "Sleepy 🌙"],
        horizontal=True,
        label_visibility="collapsed",
    )
    st.session_state.mood = mood_choice

    mood_map = {
        "Missing Rahul 🥺": ("miss_you", "🥺 I Miss You Hug"),
        "Had a rough day 🌧️": ("bad_day", "🌧️ The Bad Day Hug"),
        "Need extra love 🥰": ("tightest", "🥰 The Tightest Hug"),
        "Sleepy 🌙": ("goodnight", "🌙 The Goodnight Hug"),
    }
    if mood_choice in mood_map:
        rec_id, rec_label = mood_map[mood_choice]
        st.info(f"✨ **Recommended for you right now:** {rec_label}")
        if st.button(f"Open {rec_label} →", use_container_width=True):
            st.session_state.selected_hug = rec_id
            st.session_state.active_view = "hug"
            claim_hug(rec_id)
            st.rerun()

    st.markdown("---")
    st.subheader("🧸 Pick a Hug Card")

    hug_keys = list(HUGS.keys())
    for i in range(0, len(hug_keys), 2):
        cols = st.columns(2)
        for j in range(2):
            if i + j < len(hug_keys):
                key = hug_keys[i + j]
                info = HUGS[key]
                explored = " ✅" if key in st.session_state.unlocked_hugs else ""
                with cols[j]:
                    st.markdown(
                        f"""
                        <div style="background:rgba(255,255,255,0.92); border:2px solid #f472b6; border-radius:18px; padding:14px; margin-bottom:8px; min-height:95px;">
                            <div style="font-weight:700; font-size:1.05rem; color:#831843;">{info['title']}{explored}</div>
                            <div style="font-size:0.86rem; color:#9d174d; margin-top:4px;">{info['subtitle']}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    if st.button("Get Hug 💗", key=f"btn_{key}", use_container_width=True):
                        st.session_state.selected_hug = key
                        st.session_state.active_view = "hug"
                        st.session_state.squeeze_power = 0
                        st.session_state.umbrella_called = False
                        st.session_state.gift_opened = False
                        claim_hug(key)
                        st.rerun()

    st.markdown("---")
    st.subheader("🏺 Jar of Reasons Why I Love You")
    if st.button("Pull a Sweet Note from the Jar 💌", use_container_width=True):
        st.session_state.current_reason = random.choice(REASONS_I_LOVE_YOU)
    if st.session_state.current_reason:
        st.markdown(
            f'<div class="reason-pill">💖 "{st.session_state.current_reason}"</div>',
            unsafe_allow_html=True,
        )


# ==============================================================================
# VIEW 2: INDIVIDUAL HUG EXPERIENCE
# ==============================================================================
elif st.session_state.active_view == "hug" and st.session_state.selected_hug:
    hug_id = st.session_state.selected_hug
    info = HUGS[hug_id]

    if st.button("← Back to All Hugs"):
        st.session_state.active_view = "menu"
        st.rerun()

    st.markdown(f"## {info['title']}")
    st.caption(info["subtitle"])

    render_hug_animation(hug_id)

    if hug_id == "tightest":
        st.progress(min(st.session_state.squeeze_power, 100) / 100)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🫂 SQUEEZE HARDER!", use_container_width=True, type="primary"):
                st.session_state.squeeze_power += 25
                if st.session_state.squeeze_power == 100:
                    st.balloons()
                st.rerun()
        with c2:
            if st.button("🔄 Reset Meter", use_container_width=True):
                st.session_state.squeeze_power = 0
                st.rerun()

    elif hug_id == "bad_day":
        if not st.session_state.umbrella_called:
            if st.button(f"☂️ Call {YOUR_NAME}'s Umbrella Teddy", use_container_width=True, type="primary"):
                st.session_state.umbrella_called = True
                st.rerun()

    elif hug_id == "surprise":
        if not st.session_state.gift_opened:
            if st.button("🎁 OPEN GIFT BOX!", use_container_width=True, type="primary"):
                st.session_state.gift_opened = True
                st.balloons()
                st.rerun()

    st.markdown(f'<div class="hug-msg-box">{info["message"]}</div>', unsafe_allow_html=True)
    play_optional_audio(hug_id)

    if hug_id in ("miss_you", "bad_day"):
        if st.button(f"📲 Send Virtual Squeeze Back to {YOUR_NAME}!", use_container_width=True):
            st.balloons()
            st.success(f"Squeeze received! Screenshot this and send it to {YOUR_NAME} for an instant real-life hug 🤗💗")


# ==============================================================================
# VIEW 3: SCENARIOS — STORIES, SURPRISES & ARCADE GAMES
# ==============================================================================
elif st.session_state.active_view == "stories":
    if st.session_state.selected_scenario is None:
        st.subheader(f"📖 {GIRLFRIEND_NAME}'s Scenarios: Stories, Games & Surprises ✨")
        st.write(f"Pick a scenario below to read a sweet story or play a mini arcade adventure from {YOUR_NAME}:")

        for s_key, s_info in SCENARIOS.items():
            done_badge = " ✅" if s_key in st.session_state.completed_stories else ""
            btn_label = "Play Arcade Game 🕹️" if s_info.get("type") == "arcade" else "Open Story & Surprise 💌"
            st.markdown(
                f"""
                <div style="background:rgba(255,255,255,0.92); border:2px solid #f472b6; border-radius:18px; padding:16px; margin-bottom:10px;">
                    <div style="font-weight:700; font-size:1.1rem; color:#831843;">{s_info['title']}{done_badge}</div>
                    <div style="font-size:0.9rem; color:#9d174d; margin-top:4px;">{s_info['subtitle']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(btn_label, key=f"story_btn_{s_key}", use_container_width=True, type="primary"):
                st.session_state.selected_scenario = s_key
                st.session_state.story_step = 0
                st.session_state.story_surprise_opened = False
                st.session_state.chapter_guess = None
                st.session_state.bonus_smile_note = None
                if s_info.get("type") == "arcade":
                    reset_jungle_game()
                st.rerun()

        st.markdown("---")
        st.subheader(f"😊 {GIRLFRIEND_NAME}'s Instant Smile Machine")
        st.caption("Need a quick laugh or a burst of love right this second? Tap the button below!")
        if st.button("✨ Press for an Instant Smile! 😊", use_container_width=True):
            choices = [n for n in INSTANT_SMILE_NOTES if n != st.session_state.instant_smile]
            st.session_state.instant_smile = random.choice(choices)
        if st.session_state.instant_smile:
            st.markdown(
                f'<div class="reason-pill">{st.session_state.instant_smile}</div>',
                unsafe_allow_html=True,
            )

    else:
        s_key = st.session_state.selected_scenario
        scenario = SCENARIOS[s_key]

        if scenario.get("type") == "arcade":
            render_argue_in_jungle_arcade()
        else:
            pages = scenario["pages"]
            step = st.session_state.story_step
            total_pages = len(pages)

            if st.button("← Back to All Scenarios"):
                st.session_state.selected_scenario = None
                st.session_state.story_step = 0
                st.session_state.story_surprise_opened = False
                st.session_state.chapter_guess = None
                st.session_state.bonus_smile_note = None
                st.rerun()

            st.markdown(f"## {scenario['title']}")
            st.caption(f"Page {step + 1} of {total_pages}")
            st.progress((step + 1) / total_pages)

            st.markdown(f'<div class="story-card">{pages[step]}</div>', unsafe_allow_html=True)

            if scenario.get("has_guess") and step == 1:
                st.markdown(f"**Psst—quick guess before you turn the page:** What was going through {YOUR_NAME}'s head?")
                g1, g2, g3 = st.columns(3)
                with g1:
                    if st.button("How is Hala this cute? 🤔", use_container_width=True):
                        st.session_state.chapter_guess = "Correct! Honestly, it's still an unsolved mystery 😍"
                with g2:
                    if st.button("I need a Hala hug ASAP 🥺", use_container_width=True):
                        st.session_state.chapter_guess = "1000% accurate. Still waiting to collect it in person! 🤗"
                with g3:
                    if st.button("Both, obviously 😌", use_container_width=True):
                        st.session_state.chapter_guess = "Ding ding ding! You know me way too well 💖"
                if st.session_state.chapter_guess:
                    st.success(st.session_state.chapter_guess)

            nav_prev, nav_next = st.columns(2)
            with nav_prev:
                if step > 0:
                    if st.button("← Previous Page", use_container_width=True):
                        st.session_state.story_step -= 1
                        st.rerun()
            with nav_next:
                if step < total_pages - 1:
                    if st.button("Next Page →", use_container_width=True, type="primary"):
                        st.session_state.story_step += 1
                        st.rerun()

            if step == total_pages - 1:
                st.markdown("---")
                if not st.session_state.story_surprise_opened:
                    if st.button("🎁 Tap to Open Your Surprise!", use_container_width=True, type="primary"):
                        st.session_state.story_surprise_opened = True
                        st.session_state.completed_stories.add(s_key)
                        st.balloons()
                        st.rerun()
                else:
                    render_story_surprise_animation()
                    st.markdown(
                        f"""<div class="hug-msg-box"><h4 style="margin-top:0;">{scenario['surprise_title']}</h4>{scenario['surprise_message']}</div>""",
                        unsafe_allow_html=True,
                    )
                    b1, b2 = st.columns(2)
                    with b1:
                        if st.button("🌟 Pop a Bonus Smile Note!", use_container_width=True):
                            choices = [n for n in INSTANT_SMILE_NOTES if n != st.session_state.bonus_smile_note]
                            st.session_state.bonus_smile_note = random.choice(choices)
                    with b2:
                        if st.button(f"😊 Tell {YOUR_NAME} I Smiled!", use_container_width=True, type="primary"):
                            st.balloons()
                            st.success(f"Yay! Take a screenshot and send it to {YOUR_NAME} right now for bonus hugs & kisses 😘💗")
                    if st.session_state.bonus_smile_note:
                        st.markdown(f'<div class="reason-pill">{st.session_state.bonus_smile_note}</div>', unsafe_allow_html=True)


# ==============================================================================
# VIEW 4: SECRET 8TH VIP HUG (MINI LOVE QUIZ)
# ==============================================================================
elif st.session_state.active_view == "quiz":
    if st.button("← Back to All Hugs"):
        st.session_state.active_view = "menu"
        st.rerun()

    if not st.session_state.quiz_passed:
        st.subheader("🔒 Unlock the Secret VIP Hug")
        st.write(f"Answer these 3 tiny questions to prove you're {YOUR_NAME}'s favorite person:")

        q1 = QUIZ_QUESTIONS[0]
        a1 = st.radio(q1["question"], q1["options"])

        q2 = QUIZ_QUESTIONS[1]
        a2 = st.text_input(q2["question"], placeholder=q2["placeholder"])

        q3 = QUIZ_QUESTIONS[2]
        a3 = st.radio(q3["question"], q3["options"])

        if st.button("Unlock Secret Hug 🔓", type="primary", use_container_width=True):
            ok1 = a1 == q1["answer"]
            ok2 = a2.strip().lower() == q2["answer"].strip().lower()
            ok3 = a3 == q3["answer"]
            if ok1 and ok2 and ok3:
                st.session_state.quiz_passed = True
                st.balloons()
                st.rerun()
            else:
                st.error("Hmm, close! Check your answers (hint: her cute nickname!) 💕")
    else:
        st.subheader("👑 Secret VIP Hug Unlocked!")
        render_hug_animation("secret_vip")
        st.markdown(
            f"""<div class="hug-msg-box">"No matter how many miles, busy days, or sleepless nights come between us—my arms will always belong to you, {GIRLFRIEND_NICKNAME}. You are my favorite chapter." ❤️</div>""",
            unsafe_allow_html=True,
        )


# ==============================================================================
# VIEW 5: HUG BANK & REAL-LIFE VOUCHERS
# ==============================================================================
elif st.session_state.active_view == "vouchers":
    if st.button("← Back to All Hugs"):
        st.session_state.active_view = "menu"
        st.rerun()

    st.subheader(f"🎟️ {GIRLFRIEND_NAME}'s Real-Life Hug Vouchers")
    explored_count = len(st.session_state.unlocked_hugs)

    if explored_count < 3:
        st.warning(f"Explore at least **3 different hugs** in the collection to unlock your real-life vouchers! ({explored_count}/3 unlocked)")
    else:
        st.success(f"Yay! You unlocked real-life vouchers! Screenshot any claimed voucher and send it to {YOUR_NAME} to redeem! 💕")
        vouchers = [
            "🎟️ 10-Minute Non-Stop Tight Cuddle",
            "🎟️ Hot Chocolate + Lemon Flavour Chips Date",
            "🎟️ Extra-Garlic Shawarma Treat on Rahul",
            f"🎟️ 5 Forehead Kisses on Demand for {GIRLFRIEND_NICKNAME}",
            "🎟️ Late-Night Movie & Blanket Fort",
        ]
        for v in vouchers:
            c1, c2 = st.columns([3, 1])
            with c1:
                st.markdown(f"**{v}**")
            with c2:
                already = v in st.session_state.claimed_vouchers
                if st.button("Claimed ✅" if already else "Claim!", key=f"v_{v}", disabled=already):
                    st.session_state.claimed_vouchers.append(v)
                    st.balloons()
                    st.rerun()


# ==============================================================================
# FOOTER & HIDDEN EASTER EGG
# ==============================================================================
st.markdown("<br><hr>", unsafe_allow_html=True)
f1, f2 = st.columns([5, 1])
with f1:
    st.caption(f"Made with endless love by {YOUR_NAME} exclusively for {GIRLFRIEND_NAME} 💗")
with f2:
    if st.button("✨", help="Psst...?", key="secret_egg"):
        st.session_state.easter_egg_clicks += 1

if st.session_state.easter_egg_clicks >= 3:
    st.markdown(
        f"""<div class="hug-msg-box">{SECRET_LOVE_LETTER}</div>""",
        unsafe_allow_html=True,
    )
elif st.session_state.easter_egg_clicks > 0:
    st.caption(f"✨ Keep tapping... ({st.session_state.easter_egg_clicks}/3)")
