import random
import base64
import time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

def render_avatar_pair_component(rahul_svg: str, hala_svg: str, height: int = 150, caption: str = ""):
    """Render the supplied inline SVG avatars inside a self-contained Streamlit HTML iframe."""
    html = f"""
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
      * {{ box-sizing: border-box; }}
      body {{ margin:0; background:transparent; font-family:Arial,sans-serif; }}
      .pair {{ min-height:{height-8}px; width:100%; display:flex; justify-content:center; align-items:flex-end; gap:12px; padding:8px 4px 2px; }}
      .person {{ display:flex; flex-direction:column; align-items:center; animation:bob 2s ease-in-out infinite; }}
      .person:nth-child(2) {{ animation-delay:.35s; }}
      svg {{ width:clamp(66px, 17vw, 104px); height:auto; max-height:125px; }}
      .name {{ margin-top:2px; font-size:11px; font-weight:700; letter-spacing:.6px; color:#831843; }}
      @keyframes bob {{ 0%,100% {{ transform:translateY(0); }} 50% {{ transform:translateY(-5px); }} }}
      @media (prefers-reduced-motion: reduce) {{ .person {{ animation:none; }} }}
    </style></head><body>
      <div class="pair"><div class="person">{rahul_svg}<div class="name">RAHUL</div></div>
      <div class="person">{hala_svg}<div class="name">HALA</div></div></div>
    </body></html>
    """
    components.html(html, height=height, scrolling=False)


def avatar_as_img(svg_markup: str, width: int = 78, height: int = 94) -> str:
    """Embed an inline SVG avatar as a data image so Markdown never prints SVG source."""
    encoded = base64.b64encode(svg_markup.encode("utf-8")).decode("ascii")
    return (
        f'<img src="data:image/svg+xml;base64,{encoded}" '
        f'width="{width}" height="{height}" alt="Personalised avatar" '
        f'style="display:inline-block;object-fit:contain;vertical-align:bottom;max-width:42vw;" />'
    )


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
    # Use IANA timezone rules rather than a hard-coded UTC offset.
    return datetime.now(ZoneInfo("Asia/Kolkata")).hour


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
    st.session_state.portal_awake = 85
    st.session_state.portal_love = 80
    st.session_state.portal_log = ""
    st.session_state.portal_argued = False
    st.session_state.portal_snacks = set()
    st.session_state.portal_boosts = set()
    st.session_state.portal_ending = ""


# ==============================================================================
# SESSION STATE INITIALIZATION
# ==============================================================================
defaults = {
    "active_view": "menu",
    "ny_subtab": "party",  # 'party', 'game1', 'game2', 'lanterns'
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
    "ny_toast_count": 0,
    "ny_kiss_count": 0,
    "ny_date_love": 75,
    "ny_reaction_msg": f"Tap any treat, pop balloons & fireworks, send Mwaahhh kisses, or pick a date moment below! 💕✨",
    "ny_last_action": "idle",  # idle, toast, chips, shawarma, kiss, hug, gift, song, whisper, party_boom
    "ny_hala_mood_reply": "",
    "ny_envelopes_opened": set(),
    "ny_wishes": [
        f"More late-night talks, hot chocolate & zero distance in 2027 — {YOUR_NAME} ❤️",
        f"Endless lemon chips, shawarma dates & forehead kisses for {GIRLFRIEND_NICKNAME} ✨",
    ],
    "ny_lantern_just_lit": False,
    "ny_wrapped_idx": 0,
    # Time-Portal Rescue
    "portal_stage": 1,
    "portal_awake": 85,
    "portal_love": 80,
    "portal_log": "",
    "portal_argued": False,
    "portal_snacks": set(),
    "portal_boosts": set(),
    "portal_ending": "",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v.copy() if isinstance(v, (list, dict, set)) else v


# ==============================================================================
# CUSTOM CSS STYLING (100% PINK ROMANTIC THEME + CRISP VISIBILITY)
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
        max-width: 1160px;
        padding-top: 1.3rem;
        padding-bottom: 2.5rem;
    }

    h1, h2, h3, h4, p, span, label, div {
        font-family: 'Quicksand', sans-serif;
    }

    .stMarkdown, .stCaption, label, p, h1, h2, h3, h4 {
        color: #500724 !important;
    }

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

    .hero-box {
        background: rgba(255, 255, 255, 0.92);
        border: 2.5px solid #f472b6;
        border-radius: 24px;
        padding: 18px 20px;
        text-align: center;
        box-shadow: 0 10px 28px rgba(236, 72, 153, 0.16);
        margin-bottom: 14px;
    }

    .hug-msg-box {
        background: rgba(255, 255, 255, 0.95);
        border: 2px solid #fbcfe8;
        border-left: 6px solid #ec4899;
        border-radius: 16px;
        padding: 16px 20px;
        font-size: 1.06rem;
        line-height: 1.6;
        color: #500724 !important;
        box-shadow: 0 6px 20px rgba(236, 72, 153, 0.14);
        margin: 10px 0;
    }

    .story-card {
        background: rgba(255, 255, 255, 0.95);
        border: 2.5px solid #f9a8d4;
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
        margin: 10px 0;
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
        font-weight: 800 !important;
        box-shadow: 0 4px 12px rgba(236, 72, 153, 0.28);
    }
    div.stButton > button[kind="primary"] p {
        color: #ffffff !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(236, 72, 153, 0.3);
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

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fff1f5 0%, #ffe4ec 100%);
        border-right: 2px solid #f9a8d4;
    }
    /* Mobile layout and accessibility */
    @media (max-width: 760px) {
        .block-container { padding-left: 0.8rem; padding-right: 0.8rem; padding-top: 0.8rem; }
        div.stButton > button { min-height: 46px; white-space: normal; line-height: 1.25; }
        h1 { font-size: 1.65rem !important; }
        h2 { font-size: 1.35rem !important; }
        h3 { font-size: 1.15rem !important; }
    }
    /* Comprehensive phone layout: prevent clipped columns, canvases and embedded scenes. */
    @media (max-width: 768px) {
        .block-container { width: 100% !important; max-width: 100% !important; padding: .65rem .7rem 5rem !important; }
        [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: .65rem !important; }
        [data-testid="column"] { min-width: 100% !important; width: 100% !important; flex: 1 1 100% !important; }
        div[data-testid="stVerticalBlock"] { gap: .65rem !important; }
        iframe { max-width: 100% !important; }
        img, svg, canvas, video { max-width: 100% !important; }
        div[data-testid="stMarkdownContainer"] { overflow-wrap: anywhere; }
        div.stButton > button { width: 100% !important; min-height: 46px !important; padding: .55rem .7rem !important; font-size: .92rem !important; white-space: normal !important; }
        h1 { font-size: 1.55rem !important; line-height: 1.2 !important; }
        h2 { font-size: 1.3rem !important; line-height: 1.25 !important; }
        h3 { font-size: 1.12rem !important; line-height: 1.25 !important; }
        .stProgress, [data-testid="stProgress"] { width: 100% !important; }
        pre, code { white-space: pre-wrap !important; overflow-wrap: anywhere !important; }
    }
    @media (max-width: 420px) {
        .block-container { padding-left: .55rem !important; padding-right: .55rem !important; }
        div.stButton > button { font-size: .86rem !important; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; }
    }
        @media (max-width: 768px) {
            .block-container { padding-left: 0.85rem !important; padding-right: 0.85rem !important; }
            h1 { font-size: 1.65rem !important; line-height: 1.25 !important; }
            h2 { font-size: 1.35rem !important; }
            h3 { font-size: 1.15rem !important; }
            div.stButton > button { min-height: 2.8rem; white-space: normal; }
            div[data-testid="stExpander"] summary { font-size: 1rem; }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# INTERACTIVE HUMAN AVATARS (LOOKING AT EACH OTHER + POSES & EXPRESSIONS)
# ==============================================================================
def get_human_avatar_svg(
    who: str = "rahul",
    expression: str = "happy",
    pose: str = "stand",
    holding: str = "none",
    look: str = "auto",
    width: int = 132,
    height: int = 156,
):
    """
    Male ('rahul') & Female ('hala') avatars with RAHUL / HALA written on shirts.
    look='auto' makes Rahul (left) look right toward Hala, and Hala (right) look left toward Rahul!
    """
    is_hala = who.lower() == "hala"
    if look == "auto":
        gaze_dx = -2.2 if is_hala else 2.2
    elif look == "right":
        gaze_dx = 2.2
    elif look == "left":
        gaze_dx = -2.2
    else:
        gaze_dx = 0.0

    skin = "#f6c8a8" if is_hala else "#ecc09d"
    skin_shadow = "#e6ae87" if is_hala else "#d9a47c"
    shirt_main = "#ec4899" if is_hala else "#3b82f6"
    shirt_dark = "#be185d" if is_hala else "#1d4ed8"
    shirt_text = "HALA" if is_hala else "RAHUL"

    # Pose transforms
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

    # Eyes looking toward each other!
    if expression == "sleepy":
        eyes = '<path d="M39 51 Q44 55 49 51" stroke="#1e1b18" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M61 51 Q66 55 71 51" stroke="#1e1b18" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    elif expression == "shy":
        eyes = '<path d="M39 51 Q44 45 49 51" stroke="#1e1b18" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M61 51 Q66 45 71 51" stroke="#1e1b18" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    elif expression == "wink":
        eyes = f'<circle cx="{44+gaze_dx*0.5}" cy="50" r="3.6" fill="#1e1b18"/><circle cx="{43+gaze_dx*0.5}" cy="48.8" r="1.3" fill="white"/><path d="M61 51 Q66 47 71 51" stroke="#1e1b18" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    elif expression == "love":
        eyes = '<text x="38" y="54" font-size="11">😍</text><text x="60" y="54" font-size="11">💖</text>'
    elif expression == "excited":
        eyes = '<text x="39" y="54" font-size="11">✨</text><text x="61" y="54" font-size="11">✨</text>'
    else:
        eyes = (
            f'<circle cx="44" cy="50" r="4.3" fill="#ffffff"/>'
            f'<circle cx="{44+gaze_dx}" cy="50" r="2.8" fill="#1e1b18"/>'
            f'<circle cx="{43.2+gaze_dx}" cy="48.9" r="1" fill="#ffffff"/>'
            f'<circle cx="66" cy="50" r="4.3" fill="#ffffff"/>'
            f'<circle cx="{66+gaze_dx}" cy="50" r="2.8" fill="#1e1b18"/>'
            f'<circle cx="{65.2+gaze_dx}" cy="48.9" r="1" fill="#ffffff"/>'
        )

    blush_opacity = "0.92" if expression in ("blush", "shy", "love", "excited") else "0.52"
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
# CUTE LIVE-ONLY CLICKABLE PINK LOVE-TICKET COUNTDOWN
# ==============================================================================
def render_dual_countdown():
    """
    Live-only cute pink romantic countdown widget for Rahul Time & Hala Time.
    Clicking either clock or the center heart badge pops sweet surprise messages!
    """
    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body { margin: 0; font-family: 'Quicksand', system-ui, sans-serif; background: transparent; overflow: hidden; }
      .ticket {
        position: relative; width: 100%; border-radius: 26px;
        background: linear-gradient(135deg, #fff0f6 0%, #ffd6e7 52%, #fbcfe8 100%);
        border: 3px dashed #ec4899; padding: 15px 18px; box-sizing: border-box;
        box-shadow: 0 10px 28px rgba(236, 72, 153, 0.22); overflow: hidden;
      }
      canvas#fwCanvas { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 1; }
      .content { position: relative; z-index: 2; }
      .banner { text-align: center; font-weight: 800; font-size: 16px; color: #9d174d; margin-bottom: 12px; }
      .row { display: grid; grid-template-columns: 1fr auto 1fr; gap: 12px; align-items: center; }
      .clock-card {
        background: rgba(255, 255, 255, 0.94); border: 2.5px solid #f472b6; border-radius: 20px;
        padding: 12px; text-align: center; cursor: pointer;
        transition: transform 0.18s ease, box-shadow 0.18s ease;
        box-shadow: 0 5px 16px rgba(236, 72, 153, 0.15);
      }
      .clock-card:hover { transform: translateY(-3px) scale(1.015); box-shadow: 0 8px 20px rgba(236, 72, 153, 0.28); }
      .clock-card.rahul { border-color: #60a5fa; }
      .clock-card.hala  { border-color: #ec4899; }
      .who-title { font-size: 15px; font-weight: 800; margin-bottom: 3px; }
      .live-now { font-size: 12px; color: #831843; font-weight: 700; margin-bottom: 8px; }
      .digits {
        font-size: 22px; font-weight: 800; letter-spacing: 0.8px; color: #ffffff;
        background: linear-gradient(90deg, #ec4899, #ff4d79); border-radius: 13px; padding: 8px 6px; margin-bottom: 7px;
      }
      .clock-card.rahul .digits { background: linear-gradient(90deg, #3b82f6, #ec4899); }
      .status-pill { display: inline-block; font-size: 11.5px; font-weight: 800; padding: 3px 10px; border-radius: 999px; background: #fce7f3; color: #9d174d; }
      .center-heart-btn {
        background: linear-gradient(135deg, #ff4d79, #ec4899); color: white; border: 3px solid #ffffff;
        width: 66px; height: 66px; border-radius: 50%; font-size: 26px; cursor: pointer;
        box-shadow: 0 6px 18px rgba(236, 72, 153, 0.35); display: flex; flex-direction: column;
        align-items: center; justify-content: center; animation: pulseHeart 1.5s infinite ease-in-out;
      }
      .center-heart-btn span { font-size: 9px; font-weight: 800; margin-top: -2px; }
      @keyframes pulseHeart { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.09); } }
      .click-msg-box {
        margin-top: 12px; background: #ffffff; border: 2px solid #ec4899; border-radius: 16px;
        padding: 9px 14px; text-align: center; color: #831843; font-weight: 800; font-size: 13.5px;
        box-shadow: 0 4px 12px rgba(236, 72, 153, 0.16);
      }
      @media (max-width: 640px) {
        body { overflow: visible; }
        .ticket { padding: 12px 9px !important; }
        .content { padding: 8px !important; }
        .row { grid-template-columns: 1fr !important; gap: 12px !important; }
        .clock-card { width: 100%; padding: 12px 10px !important; }
        .who-title { font-size: 17px !important; }
        .live-now { font-size: 12px !important; }
        .digits { font-size: clamp(19px, 5.5vw, 25px) !important; letter-spacing: .3px !important; }
        .center-heart-btn { margin: 4px auto 0; }
      }
    </style>
    </head>
    <body>
      <div class="ticket">
        <canvas id="fwCanvas"></canvas>
        <div class="content">
          <div class="banner" id="mainBanner">🎀 Live Love-Ticket Countdown to 2027 (Tap Any Card for a Sweet Note!) 🎀</div>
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
          if (who === "rahul") { box.innerText = rahulMsgs[mIdx.rahul % rahulMsgs.length]; mIdx.rahul++; }
          else if (who === "hala") { box.innerText = halaMsgs[mIdx.hala % halaMsgs.length]; mIdx.hala++; }
          else { box.innerText = heartMsgs[mIdx.heart % heartMsgs.length]; mIdx.heart++; }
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
          const nowUtc = Date.now();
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
        function resizeCanvas() { canvas.width = canvas.offsetWidth; canvas.height = canvas.offsetHeight; }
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
            ctx.globalAlpha = p.alpha; ctx.fillStyle = p.color;
            ctx.beginPath(); ctx.arc(p.x, p.y, 2.8, 0, Math.PI * 2); ctx.fill();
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
    components.html(html, height=570)


# ==============================================================================
# UNIFIED PARTY & MIDNIGHT DATE STAGE (BALLOONS, FIREWORKS, MWAAHHH & EYE CONTACT)
# ==============================================================================
def render_new_year_date_stage(action: str, toast_count: int, kiss_count: int):
    """
    Full-width unified Pink Party & Midnight Date Stage!
    Rahul (left) & Hala (right) face/look directly AT each other, change expressions & poses,
    with rising party balloons, animated pink fireworks, and Mwaahhh! kiss bursts.
    """
    r_expr, h_expr = "happy", "happy"
    r_pose, h_pose = "lean_right", "lean_left"
    r_hold, h_hold = "hot_chocolate", "hot_chocolate"
    gap_px = "16px"
    center_fx = "💖"
    scene_caption = f"Tap Rahul or Hala, or click any party button below! (☕ Toasts: {toast_count} • 💋 Kisses: {kiss_count})"
    burst_fx = "normal"  # 'normal', 'kiss', 'party'

    if action == "toast":
        r_expr, h_expr = "wink", "excited"
        r_pose, h_pose = "cheers", "cheers"
        r_hold, h_hold = "hot_chocolate", "hot_chocolate"
        gap_px = "4px"
        center_fx = "☕💥🍫"
        scene_caption = "CLINK! Extra-marshmallow Hot Chocolate cheers to 2027 together! 🥂💗"
        burst_fx = "party"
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
        r_pose, h_pose = "lean_right", "lean_left"
        r_hold, h_hold = "none", "hot_chocolate"
        gap_px = "-14px"
        center_fx = "💋 Mwaahhh! 💋"
        scene_caption = f"MWAAHHH!! 💋💖 Sweetest New Year kisses for my {GIRLFRIEND_NICKNAME}! 🥰"
        burst_fx = "kiss"
    elif action == "hug":
        r_expr, h_expr = "love", "shy"
        r_pose, h_pose = "hug_close", "hug_close"
        r_hold, h_hold = "none", "none"
        gap_px = "-22px"
        center_fx = "💞"
        scene_caption = f"Tight zero-escape midnight hug! {YOUR_NAME} & {GIRLFRIEND_NAME} wrapped in warmth! 🤗"
        burst_fx = "party"
    elif action == "gift":
        r_expr, h_expr = "wink", "excited"
        r_pose, h_pose = "lean_right", "jump"
        r_hold, h_hold = "gift", "gift"
        gap_px = "6px"
        center_fx = "🎁💖"
        scene_caption = f"Surprise 2027 gift delivery unlocked for {GIRLFRIEND_NAME}! ✨"
        burst_fx = "party"
    elif action == "song":
        r_expr, h_expr = "blush", "blush"
        r_pose, h_pose = "lean_right", "lean_left"
        r_hold, h_hold = "none", "none"
        gap_px = "-4px"
        center_fx = "🎶💗🎶"
        scene_caption = "Slow-dancing under pink fireworks to our favorite midnight song! 🎵"
    elif action == "whisper":
        r_expr, h_expr = "love", "blush"
        r_pose, h_pose = "lean_right", "lean_left"
        r_hold, h_hold = "hot_chocolate", "hot_chocolate"
        gap_px = "-10px"
        center_fx = "💬💘"
        scene_caption = f"{YOUR_NAME} whispered a secret New Year promise right into {GIRLFRIEND_NAME}'s ear! 🥰"
    elif action == "party_boom":
        r_expr, h_expr = "excited", "love"
        r_pose, h_pose = "jump", "jump"
        r_hold, h_hold = "hot_chocolate", "hot_chocolate"
        gap_px = "12px"
        center_fx = "🎆🎈🥂🎈🎆"
        scene_caption = "PARTY TIME!! Balloons floating up & pink fireworks booming for 2027!! 🎆🎈🎉"
        burst_fx = "party"

    rahul_svg = get_human_avatar_svg("rahul", expression=r_expr, pose=r_pose, holding=r_hold, look="auto", width=138, height=164)
    hala_svg = get_human_avatar_svg("hala", expression=h_expr, pose=h_pose, holding=h_hold, look="auto", width=138, height=164)

    balloons_html = "".join(
        f'<div class="balloon" style="left:{6 + i*11}%; animation-delay:{i*0.45}s; animation-duration:{4.2 + (i%3)*0.9}s;">{"🎈" if i%2==0 else "🩷"}</div>'
        for i in range(9)
    )

    mwaah_html = "".join(
        f'<div class="mwaah" style="left:{24 + i*12}%; top:46%; animation-delay:{i*0.28}s;">💋 Mwaahhh!</div>'
        for i in range(4)
    ) if burst_fx == "kiss" else ""

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body {{ margin:0; font-family:'Quicksand', system-ui, sans-serif; background:transparent; overflow:hidden; }}
      .stage {{
        position:relative; width:100%; height:325px; border-radius:26px;
        background: linear-gradient(135deg, #fff0f6 0%, #ffd6e7 48%, #fbcfe8 100%);
        border: 3px solid #ec4899;
        overflow:hidden; display:flex; flex-direction:column; align-items:center;
        justify-content:space-between; padding:12px 18px; box-sizing:border-box;
        box-shadow: 0 12px 30px rgba(236, 72, 153, 0.24);
      }}
      canvas#partyFw {{
        position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:1;
      }}
      @keyframes floatBalloon {{
        0% {{ transform: translateY(310px) rotate(-6deg); opacity: 0; }}
        15% {{ opacity: 0.95; }}
        50% {{ transform: translateY(120px) rotate(6deg); }}
        100% {{ transform: translateY(-70px) rotate(-5deg); opacity: 0; }}
      }}
      .balloon {{
        position:absolute; font-size:26px; z-index:2; pointer-events:none;
        animation: floatBalloon 5s infinite linear;
      }}
      @keyframes mwaahPop {{
        0% {{ transform: translateY(10px) scale(0.5); opacity: 0; }}
        25% {{ opacity: 1; transform: translateY(-12px) scale(1.15); }}
        100% {{ transform: translateY(-95px) scale(1.3); opacity: 0; }}
      }}
      .mwaah {{
        position:absolute; z-index:6; background:#ffffff; color:#be185d;
        border:2px solid #ec4899; border-radius:999px; padding:3px 10px;
        font-size:12px; font-weight:800; pointer-events:none;
        animation: mwaahPop 2.2s infinite ease-out;
      }}
      @keyframes floatUp {{ 0%{{transform:translateY(0) scale(0.8); opacity:1;}} 100%{{transform:translateY(-140px) scale(1.45); opacity:0;}} }}
      @keyframes gentleBob {{ 0%,100%{{transform:translateY(0);}} 50%{{transform:translateY(-5px);}} }}
      .avatars-row {{
        display:flex; align-items:flex-end; justify-content:center;
        gap: {gap_px}; z-index:3; margin-top:8px;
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
      .center-fx {{
        font-size:24px; font-weight:800; color:#be185d; margin-bottom:62px; z-index:4;
        animation: gentleBob 1.3s infinite; text-align:center;
      }}
      .table-bar {{
        width:95%; background:rgba(255,255,255,0.94); border:2px solid #ec4899;
        border-radius:14px; padding:8px 14px; text-align:center;
        color:#831843; font-weight:800; font-size:13.5px; z-index:4;
      }}
      .pop-heart {{ position:absolute; font-size:20px; pointer-events:none; animation:floatUp 1.8s forwards ease-out; z-index:6; }}
    </style>
    </head>
    <body>
      <div class="stage" id="stage">
        <canvas id="partyFw"></canvas>
        {balloons_html}
        {mwaah_html}

        <div style="color:#9d174d; background:rgba(255,255,255,0.85); padding:4px 16px; border-radius:999px; border:1.5px solid #f472b6; font-weight:800; font-size:13px; z-index:4;">
          🎀 {GIRLFRIEND_NICKNAME}'s Interactive Pink New Year Party • Tap Us or Send Kisses! 🎀
        </div>

        <div class="avatars-row">
          <div class="avatar-btn" onclick="tapAvatar('rahul', event)">
            <div class="speech" id="speechRahul">Mwaahhh Balwah! 💋</div>
            {rahul_svg}
          </div>
          <div class="center-fx">{center_fx}</div>
          <div class="avatar-btn" onclick="tapAvatar('hala', event)">
            <div class="speech" id="speechHala">Best Party Ever! 🎈💖</div>
            {hala_svg}
          </div>
        </div>

        <div class="table-bar">{scene_caption}</div>
      </div>

      <script>
        const BURST_MODE = "{burst_fx}";
        const rahulLines = [
          "Mwaahhh! Come here! 💋💙",
          "Looking so cute tonight! ✨",
          "Hot chocolate cheers! ☕🍫",
          "Forever yours! ❤️"
        ];
        const halaLines = [
          "Best midnight party ever! 🎈💖",
          "Mwaahhh right back! 💋",
          "Lemon chips + Shawarma time! 🍋🌯",
          "Happy 2027, Rahul! 🎆"
        ];
        let rIdx = 0, hIdx = 0;

        function spawnPop(x, y, txt) {{
          const el = document.createElement("div");
          el.className = "pop-heart";
          el.innerText = txt;
          el.style.left = x + "px";
          el.style.top = y + "px";
          document.getElementById("stage").appendChild(el);
          setTimeout(() => el.remove(), 1800);
        }}

        function tapAvatar(who, evt) {{
          const stageRect = document.getElementById("stage").getBoundingClientRect();
          const x = evt.clientX - stageRect.left - 15;
          const y = evt.clientY - stageRect.top - 10;
          const icons = ["💋 Mwaahhh!", "💖", "🎈", "✨"];
          for (let i = 0; i < 4; i++) {{
            setTimeout(() => spawnPop(x + (Math.random()*50 - 25), y, icons[i % icons.length]), i * 110);
          }}
          spawnBurst(x, y);
          if (who === "rahul") {{
            const b = document.getElementById("speechRahul");
            b.innerText = rahulLines[rIdx % rahulLines.length];
            rIdx++; b.classList.add("show");
            setTimeout(() => b.classList.remove("show"), 2300);
          }} else {{
            const b = document.getElementById("speechHala");
            b.innerText = halaLines[hIdx % halaLines.length];
            hIdx++; b.classList.add("show");
            setTimeout(() => b.classList.remove("show"), 2300);
          }}
        }}

        // Continuous subtle pink fireworks (extra intense on party_boom / toast!)
        const canvas = document.getElementById("partyFw");
        const ctx = canvas.getContext("2d");
        let parts = [];
        function resize() {{ canvas.width = canvas.offsetWidth; canvas.height = canvas.offsetHeight; }}
        window.addEventListener("resize", resize);
        resize();

        function spawnBurst(bx, by) {{
          const x = bx ?? (Math.random() * canvas.width);
          const y = by ?? (Math.random() * (canvas.height * 0.55) + 20);
          const cols = ["#ec4899", "#f43f5e", "#f59e0b", "#3b82f6", "#a855f7", "#ffffff"];
          const col = cols[Math.floor(Math.random() * cols.length)];
          for (let i = 0; i < 20; i++) {{
            const a = (Math.PI * 2 * i) / 20;
            const s = Math.random() * 2.6 + 1;
            parts.push({{ x, y, vx: Math.cos(a)*s, vy: Math.sin(a)*s, a: 1, col }});
          }}
        }}

        if (BURST_MODE === "party") {{
          spawnBurst(canvas.width * 0.25, 70);
          spawnBurst(canvas.width * 0.75, 70);
        }}

        function fwLoop() {{
          ctx.clearRect(0, 0, canvas.width, canvas.height);
          const freq = BURST_MODE === "party" ? 0.09 : 0.035;
          if (Math.random() < freq) spawnBurst();
          parts = parts.filter(p => p.a > 0.03);
          for (const p of parts) {{
            p.x += p.vx; p.y += p.vy; p.vy += 0.035; p.a *= 0.96;
            ctx.globalAlpha = p.a; ctx.fillStyle = p.col;
            ctx.beginPath(); ctx.arc(p.x, p.y, 2.7, 0, Math.PI * 2); ctx.fill();
          }}
          ctx.globalAlpha = 1;
          requestAnimationFrame(fwLoop);
        }}
        fwLoop();
      </script>
    </body>
    </html>
    """
    components.html(html, height=335)


# ==============================================================================
# GAME 1: CATCH THE 2027 SPARKS! (SLOWER SPEED + SUDDEN SWEET SURPRISE EVENT!)
# ==============================================================================
def render_catch_2027_sparks_game():
    """
    Slower, easy-to-catch pink Canvas game with visible glowing snack badges
    AND sudden Golden Sweet Surprises (💌) that float down with romantic notes!
    """
    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
      body { margin: 0; font-family: 'Quicksand', system-ui, sans-serif; background: transparent; color: #500724; user-select: none; -webkit-user-select: none; }
      .game-box {
        width: 100%; max-width: 840px; margin: 0 auto;
        background: linear-gradient(135deg, #fff1f5, #ffe4ec);
        border: 3px solid #ec4899; border-radius: 22px; padding: 12px; box-sizing: border-box;
        box-shadow: 0 12px 30px rgba(236, 72, 153, 0.22);
      }
      .hud { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; font-weight: 800; font-size: 14px; }
      .pill { background: #ffffff; color: #831843; padding: 6px 13px; border-radius: 999px; border: 2px solid #f472b6; }
      canvas#gameCanvas {
        width: 100%; height: 410px; display: block; border-radius: 16px; border: 2px solid #f472b6;
        background: linear-gradient(180deg, #fbcfe8 0%, #f472b6 55%, #db2777 100%);
        touch-action: none; cursor: pointer;
      }
      .controls { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 10px; }
      .btn { background: linear-gradient(90deg, #ec4899, #ff4d79); color: white; border: 2px solid #be185d; border-radius: 12px; padding: 10px 18px; font-weight: 800; font-size: 14px; cursor: pointer; }
      .btn:active { transform: scale(0.96); }
      .btn-move { flex: 1; background: #ffffff; color: #9d174d; border: 2px solid #ec4899; }
    </style>
    </head>
    <body>
      <div class="game-box">
        <div class="hud">
          <div class="pill">✨ Score: <span id="scoreEl">0</span> / 2027</div>
          <div class="pill" id="toastMsg">Catch treats, hearts & sweet surprises!</div>
          <div class="pill">🔥 Combo: <span id="comboEl">x1</span></div>
        </div>
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:0 0 9px;color:#831843;font-weight:800;font-size:13px;">
          <label for="difficulty">Choose your level:</label>
          <select id="difficulty" style="border:2px solid #ec4899;border-radius:10px;padding:7px 10px;color:#831843;background:#fff;font-weight:700;">
            <option value="easy">Easy — relaxed catching</option>
            <option value="romantic" selected>Romantic — just right</option>
            <option value="challenge">Challenge — faster treats</option>
          </select>
          <span id="milestoneEl" aria-live="polite">💗 Milestones: 500 · 1,000 · 2,027</span>
        </div>
        <canvas id="gameCanvas" width="760" height="410"></canvas>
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
          c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r);
          c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r);
          c.arcTo(x, y, x + w, y, r); c.closePath();
        }

        let playerX = canvas.width / 2;
        const playerY = canvas.height - 64;
        let targetX = playerX;
        let score = 0;
        let combo = 1;
        let won = false;
        let loveEyesTimer = 0;
        let surpriseBannerTimer = 0;
        let items = [];
        let popups = [];
        let fwParticles = [];
        let stars = Array.from({length: 36}, () => ({
          x: Math.random() * canvas.width, y: Math.random() * (canvas.height - 95),
          r: Math.random() * 2 + 1, t: Math.random() * 6.28
        }));

        const GOOD_ITEMS = [
          { emoji: "🌯", label: "Shawarma", pts: 420, ring: "#f59e0b", msg: "🌯 Shawarma Feast! +250!" },
          { emoji: "🍋", label: "Lemon Chips", pts: 320, ring: "#eab308", msg: "🍋 Lemon Chips Crunch! +180!" },
          { emoji: "☕", label: "Hot Choco", pts: 360, ring: "#92400e", msg: "☕ Cozy Hot Chocolate! +200!" },
          { emoji: "💖", label: "Heart", pts: 400, ring: "#ec4899", msg: "💖 Love for Balwah! +200!" },
          { emoji: "✨", label: "2027", pts: 300, ring: "#a855f7", msg: "✨ 2027 Spark! +150!" },
          { emoji: "💛", label: "Golden Heart", pts: 500, ring: "#eab308", msg: "💛 GOLDEN HEART! 500 bonus points for Hala!" }
        ];
        const BAD_ITEMS = [
          { emoji: "😴", label: "Sleepy", pts: -80, ring: "#475569", msg: "😴 Sleepy monster! Stay awake!" },
          { emoji: "🌧️", label: "Gloom", pts: -90, ring: "#334155", msg: "🌧️ 2026 Gloom! Dodge that!" }
        ];
        const SWEET_NOTES = [
          "💌 SURPRISE: Mwaahhh! 400 pts + Rahul loves you forever! 💋",
          "💌 SURPRISE: Golden Voucher for Shawarma + Lemon Chips Date! +400!",
          "💌 SURPRISE: You're Rahul's favorite part of 2026 & 2027! +400!",
          "💌 SURPRISE: Unlimited Hot Chocolate & Forehead Kisses! +400!"
        ];
        let sNoteIdx = 0;
        const reachedMilestones = new Set();
        const difficultyEl = document.getElementById("difficulty");
        const milestoneEl = document.getElementById("milestoneEl");
        const milestoneMessages = {
          500: "🥳 500 points! Rahul owes Hala an extra-long hug!",
          1000: "💖 1,000 points! Unlimited forehead kisses unlocked!",
          2027: "🎆 2,027 points! Your 2027 celebration is officially unlocked!"
        };

        let keys = { left: false, right: false };

        function resetGame() {
          score = 0; combo = 1; won = false; loveEyesTimer = 0; surpriseBannerTimer = 0;
          items = []; popups = []; fwParticles = []; reachedMilestones.clear();
          playerX = canvas.width / 2; targetX = playerX;
          document.getElementById("scoreEl").innerText = "0";
          document.getElementById("comboEl").innerText = "x1";
          document.getElementById("toastMsg").innerText = "Catch treats, hearts & sweet surprises!";
          milestoneEl.innerText = "💗 Milestones: 500 · 1,000 · 2,027";
        }
        document.getElementById("restartBtn").addEventListener("click", resetGame);
        difficultyEl.addEventListener("change", resetGame);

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

        function drawMiniAvatar(cx, cy, name, shirtColor, isFemale, loveEyes) {
          ctx.fillStyle = shirtColor;
          drawRoundRect(ctx, cx - 22, cy + 4, 44, 34, 9);
          ctx.fill(); ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2; ctx.stroke();

          ctx.fillStyle = "#ffffff"; ctx.font = "bold 10px Quicksand, Arial"; ctx.textAlign = "center";
          ctx.fillText(name, cx, cy + 25);

          if (isFemale) {
            ctx.fillStyle = "#2c1810";
            drawRoundRect(ctx, cx - 19, cy - 26, 38, 36, 14);
            ctx.fill();
          }
          ctx.fillStyle = isFemale ? "#f6c8a8" : "#ecc09d";
          ctx.beginPath(); ctx.arc(cx, cy - 12, 15, 0, Math.PI * 2); ctx.fill();

          ctx.fillStyle = "#1e1b18";
          ctx.beginPath(); ctx.arc(cx, cy - 16, 15, Math.PI, Math.PI * 2); ctx.fill();

          if (isFemale) {
            ctx.fillStyle = "#fde047";
            ctx.beginPath(); ctx.arc(cx + 10, cy - 23, 3.2, 0, Math.PI * 2); ctx.fill();
          }

          if (loveEyes) {
            ctx.font = "10px Arial";
            ctx.fillText("💖", cx - 5, cy - 10);
            ctx.fillText("💖", cx + 5, cy - 10);
          } else {
            ctx.fillStyle = "#1e1b18";
            ctx.beginPath();
            ctx.arc(cx - 5, cy - 12, 2, 0, Math.PI * 2);
            ctx.arc(cx + 5, cy - 12, 2, 0, Math.PI * 2);
            ctx.fill();
          }

          ctx.strokeStyle = "#9f1239"; ctx.lineWidth = 1.8;
          ctx.beginPath(); ctx.arc(cx, cy - 8, 5, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke();
        }

        function drawVisibleSnackBadge(it) {
          ctx.save();
          if (it.isSurprise) {
            // Golden glowing halo for sudden sweet surprise!
            ctx.fillStyle = "#fef08a";
            ctx.beginPath(); ctx.arc(it.x, it.y, 26 + Math.sin(frame * 0.2) * 3, 0, Math.PI * 2); ctx.fill();
          }
          ctx.fillStyle = it.isBad ? "#f1f5f9" : "#ffffff";
          ctx.beginPath(); ctx.arc(it.x, it.y, 21, 0, Math.PI * 2); ctx.fill();
          ctx.lineWidth = 3.2; ctx.strokeStyle = it.ring; ctx.stroke();

          ctx.font = "23px Arial"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
          ctx.fillText(it.emoji, it.x, it.y + 1);

          ctx.fillStyle = it.isSurprise ? "#b45309" : (it.isBad ? "#334155" : "#831843");
          drawRoundRect(ctx, it.x - 32, it.y + 17, 64, 14, 7);
          ctx.fill();
          ctx.fillStyle = "#ffffff"; ctx.font = "bold 9px Quicksand, Arial";
          ctx.fillText(it.label, it.x, it.y + 24);
          ctx.restore();
        }

        function spawnItem() {
          const isBad = Math.random() < (difficultyEl.value === "challenge" ? 0.14 : 0.06);
          const def = isBad
            ? BAD_ITEMS[Math.floor(Math.random() * BAD_ITEMS.length)]
            : GOOD_ITEMS[Math.floor(Math.random() * GOOD_ITEMS.length)];
          items.push({
            x: Math.random() * (canvas.width - 90) + 45,
            y: -25,
            vy: (Math.random() * 0.75 + 1.25) * (difficultyEl.value === "easy" ? 0.72 : difficultyEl.value === "challenge" ? 1.45 : 1), // Level-aware speed
            sway: 0,
            isBad,
            isSurprise: false,
            ...def
          });
        }

        function spawnSweetSurprise() {
          surpriseBannerTimer = 110;
          items.push({
            x: Math.random() * (canvas.width - 140) + 70,
            y: -30,
            vy: 0.92, // Gentle float so the surprise letter is easy to catch!
            sway: 1.6,
            isBad: false,
            isSurprise: true,
            emoji: "💌",
            label: "Sweet Gift!",
            pts: 400,
            ring: "#f59e0b",
            msg: SWEET_NOTES[sNoteIdx++ % SWEET_NOTES.length]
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

          for (const s of stars) {
            s.t += 0.04; ctx.globalAlpha = 0.45 + 0.5 * Math.sin(s.t);
            ctx.fillStyle = "#ffffff"; ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2); ctx.fill();
          }
          ctx.globalAlpha = 1;

          ctx.fillStyle = "rgba(255,255,255,0.28)";
          ctx.fillRect(0, canvas.height - 24, canvas.width, 24);

          if (keys.left) targetX -= 7;
          if (keys.right) targetX += 7;
          targetX = Math.max(60, Math.min(canvas.width - 60, targetX));
          playerX += (targetX - playerX) * 0.25;

          // Slower spawns + sudden Sweet Surprise every ~320 frames!
          const spawnEvery = difficultyEl.value === "easy" ? 42 : difficultyEl.value === "challenge" ? 38 : 40;
          if (frame % spawnEvery === 0) spawnItem();
          if (frame % 240 === 120) spawnSweetSurprise();

          if (surpriseBannerTimer > 0) {
            surpriseBannerTimer--;
            ctx.fillStyle = "rgba(255, 255, 255, 0.92)";
            drawRoundRect(ctx, canvas.width / 2 - 195, 10, 390, 32, 16);
            ctx.fill();
            ctx.fillStyle = "#be185d";
            ctx.font = "bold 13px Quicksand, Arial"; ctx.textAlign = "center";
            ctx.fillText("✨ Suddenly... a Sweet Surprise Letter Appeared! Catch it! 💌", canvas.width / 2, 30);
          }

          for (let i = items.length - 1; i >= 0; i--) {
            const it = items[i];
            it.y += it.vy;
            if (it.sway) it.x += Math.sin(frame * 0.05) * it.sway;
            drawVisibleSnackBadge(it);

            if (Math.abs(it.x - playerX) < 58 && Math.abs(it.y - playerY) < 42) {
              if (it.isBad) {
                score = Math.max(0, score + it.pts); combo = 1;
                popups.push({ x: it.x, y: it.y - 16, txt: `${it.pts}`, col: "#ffffff", life: 45 });
              } else {
                score += it.pts; combo = Math.min(5, combo + 1);
                const popTxt = it.isSurprise ? `💋 Mwaahhh! +${it.pts}` : `+${it.pts}`;
                popups.push({ x: it.x, y: it.y - 16, txt: popTxt, col: "#fef08a", life: 55 });
                if (it.isSurprise) {
                  loveEyesTimer = 110;
                  spawnFirework(it.x, it.y);
                }
                [500, 1000, 2027].forEach(mark => {
                  if (score >= mark && !reachedMilestones.has(mark)) {
                    reachedMilestones.add(mark);
                    document.getElementById("toastMsg").innerText = milestoneMessages[mark];
                    milestoneEl.innerText = milestoneMessages[mark];
                    spawnFirework(canvas.width * (mark === 500 ? 0.25 : 0.75), 95);
                  }
                });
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

          if (loveEyesTimer > 0) loveEyesTimer--;
          drawMiniAvatar(playerX - 24, playerY, "RAHUL", "#3b82f6", false, loveEyesTimer > 0);
          drawMiniAvatar(playerX + 24, playerY, "HALA", "#ec4899", true, loveEyesTimer > 0);

          for (let i = popups.length - 1; i >= 0; i--) {
            const p = popups[i];
            p.y -= 1.0; p.life--;
            ctx.fillStyle = p.col; ctx.font = "bold 17px Quicksand, Arial"; ctx.textAlign = "center";
            ctx.fillText(p.txt, p.x, p.y);
            if (p.life <= 0) popups.splice(i, 1);
          }

          if (won) {
            if (frame % 30 === 0) spawnFirework(Math.random() * canvas.width, Math.random() * 160 + 35);
            ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
            drawRoundRect(ctx, canvas.width / 2 - 220, 48, 440, 56, 14);
            ctx.fill(); ctx.strokeStyle = "#ec4899"; ctx.lineWidth = 2.5; ctx.stroke();
            ctx.fillStyle = "#be185d"; ctx.font = "bold 17px Quicksand, Arial"; ctx.textAlign = "center";
            ctx.fillText("🎆 2027 UNLOCKED! HAPPY NEW YEAR HALA! 🎆", canvas.width / 2, 73);
            ctx.fillStyle = "#831843"; ctx.font = "bold 12px Quicksand, Arial";
            ctx.fillText("Keep catching snacks & sweet letters or press New Game!", canvas.width / 2, 91);
          }

          for (let i = fwParticles.length - 1; i >= 0; i--) {
            const f = fwParticles[i];
            f.x += f.vx; f.y += f.vy; f.vy += 0.04; f.a *= 0.96;
            ctx.globalAlpha = f.a; ctx.fillStyle = f.col;
            ctx.beginPath(); ctx.arc(f.x, f.y, 2.8, 0, Math.PI * 2); ctx.fill();
            if (f.a < 0.04) fwParticles.splice(i, 1);
          }
          ctx.globalAlpha = 1;
          if (!document.hidden) requestAnimationFrame(loop);
        }
        document.addEventListener("visibilitychange", () => { if (!document.hidden) requestAnimationFrame(loop); });
        loop();
      </script>
    </body>
    </html>
    """
    components.html(html, height=560)


# ==============================================================================
# GAME 2: TIME-PORTAL RESCUE (INTERACTIVE STORY + ARCADE LIKE JUNGLE ARGUE!)
# ==============================================================================
def render_portal_arcade_scene(stage: int):
    r_expr = "love" if stage >= 5 else ("sleepy" if stage == 3 else ("wink" if stage == 2 else "happy"))
    h_expr = "shy" if stage == 6 else ("excited" if stage == 5 else ("blush" if stage == 2 else "happy"))
    r_pose = "hug_close" if stage == 6 else ("cheers" if stage == 5 else "lean_right")
    h_pose = "hug_close" if stage == 6 else ("cheers" if stage == 5 else "lean_left")
    r_hold = "hot_chocolate" if stage >= 5 else ("gift" if stage == 4 else "none")
    h_hold = "hot_chocolate" if stage >= 5 else "chips"

    rahul_svg = get_human_avatar_svg("rahul", expression=r_expr, pose=r_pose, holding=r_hold, look="auto", width=120, height=144)
    hala_svg = get_human_avatar_svg("hala", expression=h_expr, pose=h_pose, holding=h_hold, look="auto", width=120, height=144)

    if stage == 1:
        bg = "linear-gradient(135deg, #fbcfe8 0%, #f472b6 50%, #ec4899 100%)"
        mid = '<div style="font-size:38px; margin-bottom:46px; animation: spin 3s linear infinite;">🌀</div>'
        r_tag, h_tag = "I hit 2027 first! Come here!", "Hey! You left me in 2026! 😤"
        banner = "CHAPTER 1: THE 2027 TIME PORTAL!"
    elif stage == 2:
        bg = "linear-gradient(135deg, #ffe4e6 0%, #fb7185 60%, #e11d48 100%)"
        mid = '<div style="font-size:30px; margin-bottom:50px;">⚡💬⚡</div>'
        r_tag, h_tag = "Wait, I saved snacks for you!", "No excuses, owe me hugs! 🙄💖"
        banner = "CHAPTER 2: CUTE TIMEZONE ARGUMENT!"
    elif stage == 3:
        bg = "linear-gradient(135deg, #fce7f3 0%, #f9a8d4 55%, #db2777 100%)"
        mid = '<div style="font-size:32px; margin-bottom:52px;">☕⚡</div>'
        r_tag, h_tag = "2:15 AM... fighting sleep! 😴", "Stay awake for me! 💖"
        banner = "CHAPTER 3: STAY AWAKE FOR HALA TIME!"
    elif stage == 4:
        bg = "linear-gradient(135deg, #fff1f5 0%, #fbcfe8 50%, #ec4899 100%)"
        mid = '<div style="font-size:32px; margin-bottom:50px;">🍋🌯☕</div>'
        r_tag, h_tag = "Teleporting your favorites!", "Yay! Shawarma & Chips!! 🥰"
        banner = "CHAPTER 4: PACK THE 2027 FEAST!"
    elif stage == 5:
        bg = "linear-gradient(135deg, #fbcfe8 0%, #ec4899 55%, #be185d 100%)"
        mid = '<div style="font-size:34px; margin-bottom:50px;">🥂✨</div>'
        r_tag, h_tag = "Happy 2027, Balwah! 💙", "Happy 2027, Rahul! 💖"
        banner = "CHAPTER 5: MIDNIGHT HOT CHOCOLATE TOAST!"
    else:
        bg = "linear-gradient(135deg, #ff4d79 0%, #ec4899 50%, #f472b6 100%)"
        mid = '<div style="font-size:34px; margin-bottom:50px;">🎆💞🎆</div>'
        r_tag, h_tag = "Mwaahhh! Together in 2027! 💋", "Best Story Ever! 🥰"
        banner = "FINALE: ZERO DISTANCE IN HEART!"

    hearts = "".join(
        f'<div class="heart" style="left:{10 + i*14}%; bottom:18px; animation-delay:{i*0.35}s;">{"💖" if i%2==0 else "🎈"}</div>'
        for i in range(6)
    ) if stage >= 5 else ""

    html = f"""
    <style>
      body {{ margin:0; display:flex; justify-content:center; background:transparent; font-family:'Quicksand', sans-serif; overflow:hidden; }}
      .cab {{
        width:100%; max-width:740px; height:265px; border-radius:22px; border:3px solid #be185d;
        position:relative; overflow:hidden; display:flex; flex-direction:column; align-items:center;
        justify-content:space-between; padding:10px 14px 12px 14px; box-sizing:border-box;
        background: {bg}; box-shadow: 0 10px 26px rgba(236,72,153,0.28);
      }}
      .top {{ width:100%; display:flex; justify-content:space-between; font-size:12px; font-weight:800; color:#500724; background:rgba(255,255,255,0.88); padding:4px 12px; border-radius:12px; z-index:4; }}
      .bubble {{ background:white; color:#831843; padding:3px 9px; border-radius:10px; font-size:11px; font-weight:800; border:2px solid #ec4899; margin-bottom:-4px; }}
      @keyframes bounce {{ 0%,100%{{transform:translateY(0);}} 50%{{transform:translateY(-6px);}} }}
      @keyframes spin {{ 0%{{transform:rotate(0deg);}} 100%{{transform:rotate(360deg);}} }}
      @keyframes floatUp {{ 0%{{transform:translateY(10px);opacity:0;}} 30%{{opacity:1;}} 100%{{transform:translateY(-120px);opacity:0;}} }}
      .heart {{ position:absolute; font-size:18px; animation:floatUp 2.5s infinite ease-in; z-index:5; }}
      .starfield {{position:absolute;inset:0;pointer-events:none;background-image:radial-gradient(#fff 1px,transparent 1.5px);background-size:32px 32px;opacity:.45;animation:twinkle 2.5s ease-in-out infinite alternate;}}
      .portal-orbit {{position:absolute;left:50%;top:52%;width:112px;height:112px;margin:-56px;border:5px dashed rgba(255,255,255,.9);border-radius:50%;box-shadow:0 0 22px #fff,0 0 45px #ec4899;animation:spin 7s linear infinite,pulse 1.6s ease-in-out infinite;}}
      @keyframes pulse {{0%,100%{{transform:scale(.85);opacity:.65}}50%{{transform:scale(1.12);opacity:1}}}}
      @keyframes twinkle {{from{{opacity:.2}}to{{opacity:.65}}}}
      .location {{position:absolute;bottom:7px;left:10px;font-size:10px;font-weight:900;color:#831843;background:#fff9;padding:5px 8px;border-radius:18px;z-index:6;}}
      .surprise {{position:absolute;bottom:7px;right:10px;font-size:10px;font-weight:900;color:#831843;background:#fff9;padding:5px 8px;border-radius:18px;z-index:6;animation:bounce 1.2s infinite;}}
      @media(max-width:520px) {{
        .cab{{height:285px;padding:7px 5px;border-radius:17px}}
        .top{{font-size:8px;padding:4px 5px;gap:3px}}
        .bubble{{font-size:8px;padding:3px 4px;max-width:118px;text-align:center;line-height:1.2}}
        .portal-orbit{{width:86px;height:86px;margin:-43px;border-width:4px}}
        .cab svg{{max-width:30vw;height:auto}}
        .cab > div[style*="display:flex"]{{gap:5px!important}}
        .location,.surprise{{font-size:8px;padding:4px 5px;max-width:42%}}
      }}
    </style>
    <div class="cab"><div class="starfield"></div><div class="portal-orbit"></div>
      <div class="location">{['🌌 Future City','⚡ Timezone Bridge','🌙 Sleepy Night Station','🍋 Portal Snack Market','🎆 Midnight Plaza','💞 Reunion Garden'][min(stage-1,5)]}</div>
      <div class="surprise">{['✨ Portal discovered!','🎁 Surprise: bonus hugs!','☕ Energy rescue!','🌯 Treat delivery!','🎇 Midnight unlocked!','💋 Reunion surprise!'][min(stage-1,5)]}</div>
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
    components.html(html, height=275)


def render_time_portal_game():
    stage = st.session_state.portal_stage
    awake = st.session_state.portal_awake
    love = st.session_state.portal_love

    st.markdown(
        f"""
        <div class="arcade-hud">
            <div style="display:flex; justify-content:space-between; font-weight:700; font-size:0.98rem;">
                <span>💖 LOVE POWER: {"999% MAX!!" if stage == 6 else f"{love}%"}</span>
                <span>📖 STORY CHAPTER {min(stage, 6)} / 6</span>
                <span>⚡ RAHUL ENERGY: {awake}%</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.progress(min(stage, 6) / 6, text=f"Your story together: Chapter {min(stage, 6)} of 6")
    render_portal_arcade_scene(stage)

    if stage == 1:
        st.markdown(
            f"""
            <div class="story-card">
                <b>📖 Chapter 1: The Night the Clocks Disagreed</b><br><br><span style="display:inline-block;background:#fce7f3;padding:7px 11px;border-radius:12px;">🌟 SURPRISE EVENT: A mysterious pink portal drops a note: “Your favourite person is waiting on the other side!”</span><br><br>
                It was 11:59:59 PM in <b>Rahul Time</b>. With one big sparkle, {YOUR_NAME} stepped straight into <b>2027</b>—while <b>Hala Time</b> was still cozy at 9:30 PM on Dec 31!<br><br>
                {YOUR_NAME} looked around 2027, realized his favorite person wasn't standing beside him yet, and immediately opened a glowing pink <b>Time Portal</b>.<br><br>
                <b>Choose how {GIRLFRIEND_NAME} answers from 2026:</b>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("😤 'Hey! How dare you enter 2027 without me?!'", use_container_width=True, type="primary"):
                st.session_state.portal_stage = 2
                st.session_state.portal_log = f"{YOUR_NAME}: 'I only went ahead to decorate 2027 in pink before you arrived!' 🥺💗"
                st.rerun()
        with c2:
            if st.button("🤭 'Quick! Tell me if I'm still cute in 2027!'", use_container_width=True):
                st.session_state.portal_stage = 2
                st.session_state.portal_love = min(100, love + 5)
                st.session_state.portal_log = f"{YOUR_NAME}: 'Verified fact from the future: you somehow got EVEN cuter!' 😍"
                st.rerun()
        with c3:
            if st.button("🤝 'Reach through & hold my hand across time!'", use_container_width=True):
                st.session_state.portal_stage = 2
                st.session_state.portal_love = min(100, love + 10)
                st.session_state.portal_log = "🤝 Even across a 2.5-hour portal, holding your hand feels just like home! 💖"
                st.rerun()

    elif stage == 2:
        if st.session_state.portal_log:
            st.info(st.session_state.portal_log)
        st.markdown(
            f"""
            <div class="story-card">
                <b>⚡ Chapter 2: The Cute Timezone Argument!</b><br><br><span style="display:inline-block;background:#fff1f2;padding:7px 11px;border-radius:12px;">🎁 SURPRISE EVENT: The portal spits out a HUG TAX ticket. Rahul must pay in hugs before travelling onward.</span><br><br>
                Just like getting lost in the jungle, you both start playfully arguing over the 2 hour 30 minute gap!
                {YOUR_NAME} insists he's bringing snacks through the portal, while {GIRLFRIEND_NICKNAME} crosses her arms cutely.<br><br>
                <b>Pick your playful argument move:</b>
            </div>
            """,
            unsafe_allow_html=True,
        )
        a1, a2, a3 = st.columns(3)
        with a1:
            if st.button("🍟 Demand Lemon Chips Tax!", use_container_width=True):
                st.session_state.portal_argued = True
                st.session_state.portal_love = min(100, love + 5)
                st.session_state.portal_log = f"🍋 {YOUR_NAME}: 'Deal! Two giant bags of Lemon Flavour Chips for making you wait!'"
                st.rerun()
        with a2:
            if st.button("🙄 'My timezone is better anyway!'", use_container_width=True):
                st.session_state.portal_argued = True
                st.session_state.portal_log = f"😜 {YOUR_NAME}: 'Obviously Hala Time is better—because YOU'RE in it!'"
                st.rerun()
        with a3:
            if st.button("💋 'Fine... pay me with a Mwaahhh!'", use_container_width=True):
                st.session_state.portal_argued = True
                st.session_state.portal_love = min(100, love + 10)
                st.session_state.portal_log = "💋 *MWAAHHH!!* Instant truce! Both of you started blushing! 🥰"
                st.rerun()

        if st.session_state.portal_argued:
            if st.button("🌙 Oh no! It's 2:15 AM Rahul Time... Next Chapter →", use_container_width=True, type="primary"):
                st.session_state.portal_stage = 3
                st.session_state.portal_awake = 55
                st.session_state.portal_log = "😴 Rahul's eyelids are getting heavy waiting for midnight in Hala Time!"
                st.rerun()

    elif stage == 3:
        if st.session_state.portal_log:
            st.warning(st.session_state.portal_log)
        done = len(st.session_state.portal_boosts)
        st.markdown(
            f"""
            <div class="story-card">
                <b>😴 Chapter 3: The 2:30 AM Stay-Awake Rescue! ({done}/2 Boosts)</b><br><br><span style="display:inline-block;background:#fdf2f8;padding:7px 11px;border-radius:12px;">🪄 SURPRISE EVENT: A koala-shaped energy spirit reminds Rahul that Hala’s laugh is the strongest power-up.</span><br><br>
                {YOUR_NAME} swore he wouldn't fall asleep before <b>Hala Time</b> hits midnight! Help him stay wide awake by choosing <b>2 rescue boosts</b>:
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
                st.session_state.portal_log = "☕🍫 Warm marshmallow magic! Instant energy boost!"
                st.rerun()
        with b2:
            d2 = "chips" in st.session_state.portal_boosts
            if st.button("🍋 Lemon Chips ✅" if d2 else "🍋 Crunch Lemon Chips", disabled=d2, use_container_width=True):
                st.session_state.portal_boosts.add("chips")
                st.session_state.portal_awake = min(100, awake + 25)
                st.session_state.portal_log = "🍋 Zesty crunch! Nothing wakes you up faster!"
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
            if st.button("⚡ Wide Awake! Continue to Chapter 4 →", use_container_width=True, type="primary"):
                st.session_state.portal_stage = 4
                st.session_state.portal_log = ""
                st.rerun()

    elif stage == 4:
        if st.session_state.portal_log:
            st.success(st.session_state.portal_log)
        packed = len(st.session_state.portal_snacks)
        st.markdown(
            f"""
            <div class="story-card">
                <b>🎁 Chapter 4: The Portal Midnight Feast! ({packed}/2 Treats Sent)</b><br><br><span style="display:inline-block;background:#fff7ed;padding:7px 11px;border-radius:12px;">🚀 SURPRISE EVENT: The snack portal is unstable. Choose any two treats to power the journey to Hala.</span><br><br>
                Only a few minutes left until <b>Hala Time</b> strikes 12:00 AM! Send <b>2 favorite treats</b> through the glowing portal so you both celebrate together:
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
            if st.button("🕰️ 11:59:55 PM Hala Time! Enter Midnight →", use_container_width=True, type="primary"):
                st.session_state.portal_stage = 5
                st.rerun()

    elif stage == 5:
        st.markdown(
            f"""
            <div class="story-card">
                <b>🥂 Chapter 5: 12:00 AM Hala Time — Clocks Synced!</b><br><br>
                <b>3... 2... 1... HAPPY NEW YEAR 2027, {GIRLFRIEND_NICKNAME.upper()}!</b> 🎆🎈<br><br>
                The Time Portal vanishes into pink sparkles—now both <b>Rahul Time</b> and <b>Hala Time</b> are in 2027 together!
                {YOUR_NAME} looks right into your eyes and smiles: <i>"Worth every second of waiting."</i><br><br>
                <b>Choose your romantic New Year finale:</b>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("☕ Clink Hot Chocolate Mugs!", use_container_width=True, type="primary"):
                st.session_state.portal_ending = "☕🍫 You clinked steaming hot chocolate mugs and laughed under pink fireworks! Sweetest start to 2027!"
                st.session_state.portal_stage = 6
                st.balloons()
                st.rerun()
        with c2:
            if st.button("🤗 Run & Hug Rahul Forever!", use_container_width=True, type="primary"):
                st.session_state.portal_ending = f"🤗 You ran straight into {YOUR_NAME}'s arms for a tight, zero-escape midnight hug! Nobody is letting go!"
                st.session_state.portal_stage = 6
                st.balloons()
                st.rerun()
        with c3:
            if st.button("💋 Mwaahhh! Midnight Forehead Kiss!", use_container_width=True, type="primary"):
                st.session_state.portal_ending = f"💋✨ {YOUR_NAME} gave you a soft midnight forehead kiss ('Mwaahhh!') and whispered: 'Happy 2027, my forever girl.'"
                st.session_state.portal_stage = 6
                st.balloons()
                st.rerun()

    else:
        st.markdown(
            f"""
            <div class="hug-msg-box">
                <h3 style="margin-top:0;">🏆 TIME-PORTAL STORY COMPLETE: BOTH IN 2027! 🎆🎈</h3>
                {st.session_state.portal_ending}<br><br>
                <b>2027 Promise:</b> More real hugs, endless hot chocolates, lemon chips, shawarma nights, and infinite love for my {GIRLFRIEND_NICKNAME}! ❤️<br><br>
                <span style="font-size:1.05em;">🌟 One day, this won't be a story on a screen. It'll be us, together, making the memories for real. 🌟</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("🔄 Replay Time-Portal Story", use_container_width=True):
            reset_portal_game()
            st.rerun()


# ==============================================================================
# INTERACTIVE HALA & RAHUL LIGHTING A LANTERN TOGETHER -> WISH FLOATS TO SKY!
# ==============================================================================
def render_sky_lanterns(wishes: list, just_lit: bool = False):
    """Render a responsive sky; Streamlit's native Light button triggers the lift-off."""
    rahul = get_human_avatar_svg("rahul", expression="love" if just_lit else "happy", pose="lean_right", width=92, height=112)
    hala = get_human_avatar_svg("hala", expression="excited" if just_lit else "shy", pose="lean_left", width=92, height=112)
    lanterns = ""
    visible = wishes[-8:]
    for i, wish in enumerate(visible):
        left = 8 + (i * 17) % 82
        safe = str(wish).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
        is_new = just_lit and i == len(visible) - 1
        delay = "0s" if is_new else f"{(i * .55) % 2.5:.2f}s"
        lanterns += f'<div class="lantern {"new" if is_new else ""}" style="left:{left}%;--delay:{delay}"><div class="flame">🔥</div><div class="body">🏮</div><div class="wish">{safe}</div><div class="trail">✦ ✧ ✦</div></div>'
    html = f'''<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>
    *{{box-sizing:border-box}}body{{margin:0;background:transparent;overflow:hidden;font-family:Arial}}
    .sky{{height:410px;position:relative;overflow:hidden;border:2px solid #be185d;border-radius:22px;background:radial-gradient(ellipse at bottom,#f9a8d4,#ec4899 52%,#312e81)}}
    .title{{position:relative;z-index:8;margin:12px auto;width:max-content;max-width:94%;background:#fffffff0;color:#831843;border-radius:18px;padding:7px 12px;text-align:center;font-weight:bold;font-size:13px}}
    @keyframes rise{{0%{{transform:translateY(0) scale(.7);opacity:0}}8%{{opacity:1}}55%{{transform:translateY(-235px) translateX(9px) scale(1);opacity:1}}100%{{transform:translateY(-475px) translateX(-8px) scale(1.12);opacity:0}}}}
    @keyframes flicker{{50%{{transform:scale(1.3);filter:drop-shadow(0 0 15px #fff176)}}}}
    .lantern{{position:absolute;bottom:5px;z-index:3;display:flex;flex-direction:column;align-items:center;text-align:center;max-width:120px;animation:rise 8s var(--delay) ease-out infinite}}
    .body{{font-size:40px;filter:drop-shadow(0 0 13px #fde047) drop-shadow(0 0 22px #fb923c)}}.flame{{font-size:14px;animation:flicker .8s infinite}}.wish{{background:#fff;color:#831843;border-radius:8px;padding:3px 6px;font-size:10px;font-weight:bold;max-width:115px;overflow-wrap:anywhere}}.trail{{color:#fff7ae;letter-spacing:4px}}
    .new .body{{font-size:54px;filter:drop-shadow(0 0 20px #fff176) drop-shadow(0 0 35px #fb923c)}}.couple{{position:absolute;bottom:-5px;left:50%;transform:translateX(-50%);display:flex;align-items:end;gap:8px;z-index:5}}
    @media(max-width:520px){{.sky{{height:390px;border-radius:17px}}.lantern{{max-width:76px}}.body{{font-size:31px}}.wish{{font-size:9px;max-width:76px;padding:3px 4px}}.title{{font-size:11px;padding:6px 8px}}.couple svg{{width:66px!important;height:auto!important}}}}
    @media(prefers-reduced-motion:reduce){{.lantern,.flame{{animation:none!important}}}}
    </style></head><body><div class="sky"><div class="title">🏮 Our 2027 wishes are rising together 🏮</div>{lanterns}<div class="couple">{rahul}{hala}</div></div></body></html>'''
    components.html(html, height=425, scrolling=False)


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
            components.html(html, height=570)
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
            <span class="badge-pill">💋 Kisses: {st.session_state.ny_kiss_count}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# MAIN NAVIGATION — ORIGINAL PINK BUTTON STYLE
nav1, nav2, nav3, nav4, nav5 = st.columns(5)
with nav1:
    if st.button("HUGS 🤗", use_container_width=True, type="primary" if st.session_state.active_view == "menu" else "secondary", key="main_nav_hugs"):
        st.session_state.active_view = "menu"; st.session_state.selected_hug = None; st.session_state.selected_scenario = None; st.rerun()
with nav2:
    if st.button("🎉 2027 New Year", use_container_width=True, type="primary" if st.session_state.active_view == "new_year" else "secondary", key="main_nav_newyear"):
        st.session_state.active_view = "new_year"; st.session_state.selected_hug = None; st.session_state.selected_scenario = None; st.rerun()
with nav3:
    if st.button("📖 Stories & Games", use_container_width=True, type="primary" if st.session_state.active_view == "stories" else "secondary", key="main_nav_stories"):
        st.session_state.active_view = "stories"; st.session_state.selected_scenario = None; st.rerun()
with nav4:
    if st.button("🔒 Secret VIP Hug", use_container_width=True, type="primary" if st.session_state.active_view == "quiz" else "secondary", key="main_nav_vip"):
        st.session_state.active_view = "quiz"; st.rerun()
with nav5:
    if st.button("🎟️ Hug Vouchers", use_container_width=True, type="primary" if st.session_state.active_view == "vouchers" else "secondary", key="main_nav_vouchers"):
        st.session_state.active_view = "vouchers"; st.rerun()


# VIEW 0: 🎉 NEW YEAR 2027 CELEBRATION TAB (WITH BIG PINK BUTTON TABS!)
# ==============================================================================
if st.session_state.active_view == "new_year":
    st.markdown("<div style='height:6px;'></div>", unsafe_allow_html=True)

    # Pink button tabs keep every celebration experience under New Year.
    ny1, ny2, ny3, ny4 = st.columns(4)
    for col, label, view in [
        (ny1, "🎀 Countdown & Party", "party"),
        (ny2, "✨ Catch 2027 Sparks", "game1"),
        (ny3, "🌀 Time-Portal Story", "game2"),
        (ny4, "🏮 Lanterns & Envelopes", "lanterns"),
    ]:
        with col:
            if st.button(label, use_container_width=True, type="primary" if st.session_state.ny_subtab == view else "secondary", key=f"ny_nav_{view}"):
                st.session_state.ny_subtab = view
                st.rerun()

    st.markdown("---")

    # --------------------------------------------------------------------------
    # SUB-TAB 1: LIVE COUNTDOWN + UNIFIED BALWAH'S PARTY & MIDNIGHT DATE SCREEN
    # --------------------------------------------------------------------------
    if st.session_state.ny_subtab == "party":
        st.subheader(f"🎀 {YOUR_NAME} & {GIRLFRIEND_NAME}'s Live New Year Celebration")
        render_dual_countdown()

        # Keep controls close to the party scene so they are immediately visible.
        st.markdown("<style>.party-card{position:relative;z-index:2}.party-controls-wrap{background:linear-gradient(135deg,#fff1f5,#ffe4ec);border:2px solid #f472b6;border-radius:18px;padding:12px;margin:10px 0 16px}.party-controls-wrap button{min-height:48px;white-space:normal!important;line-height:1.2!important}@media(max-width:700px){.party-controls-wrap{padding:9px}.party-controls-wrap button{font-size:14px!important}}</style>", unsafe_allow_html=True)
        # Unified Full-Width Stage (Looking at each other, balloons, fireworks, Mwaahhh!)
        render_new_year_date_stage(
            st.session_state.ny_last_action,
            st.session_state.ny_toast_count,
            st.session_state.ny_kiss_count,
        )

        # Unified Party & Romantic Controls right underneath on the SAME screen
        st.markdown(
            f"""
            <div class="party-card">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                    <h3 style="margin:0; color:#be185d;">🎈 {GIRLFRIEND_NICKNAME}'s Interactive Party Controls</h3>
                    <div>
                        <span class="badge-pill">☕ Toasts: {st.session_state.ny_toast_count}</span>
                        <span class="badge-pill">💋 Kisses: {st.session_state.ny_kiss_count}</span>
                        <span class="badge-pill">💖 Love Meter: {min(st.session_state.ny_date_love, 100)}%</span>
                    </div>
                </div>
                <div style="margin-top:10px; background:#ffffff; border:2px solid #f472b6; border-radius:14px; padding:12px; font-weight:800; color:#831843;">
                    {st.session_state.ny_reaction_msg}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.progress(min(st.session_state.ny_date_love, 100) / 100)

        # Row 1: Party Treats, Balloons & Fireworks, Mwaahhh Kisses
        st.markdown("<div class='party-controls-wrap'>", unsafe_allow_html=True)
        p1, p2, p3, p4, p5 = st.columns(5)
        with p1:
            if st.button("☕ Clink Hot Chocolate", use_container_width=True, type="primary"):
                st.session_state.ny_toast_count += 1
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 10)
                st.session_state.ny_last_action = "toast"
                st.session_state.ny_reaction_msg = f"☕🍫 CLINK! Hot Chocolate cheers to 2027 with {GIRLFRIEND_NICKNAME}! (Toast #{st.session_state.ny_toast_count})"
                st.toast(st.session_state.ny_reaction_msg, icon="☕", duration="long")
                st.balloons()
                st.rerun()
        with p2:
            if st.button("💋 Mwaahhh! Kisses", use_container_width=True, type="primary"):
                st.session_state.ny_kiss_count += 1
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 10)
                st.session_state.ny_last_action = "kiss"
                st.session_state.ny_reaction_msg = f"💋💖 MWAAHHH!! Sweetest New Year kisses for my {GIRLFRIEND_NICKNAME}! (Kiss #{st.session_state.ny_kiss_count})"
                st.toast(st.session_state.ny_reaction_msg, icon="💋", duration="long")
                st.rerun()
        with p3:
            if st.button("🎈🎆 Balloons & Fireworks", use_container_width=True, type="primary"):
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 10)
                st.session_state.ny_last_action = "party_boom"
                st.session_state.ny_reaction_msg = "🎈🎆 PARTY TIME! Pink balloons floating up & fireworks booming for 2027!"
                st.toast(st.session_state.ny_reaction_msg, icon="🎆", duration="long")
                st.balloons()
                st.rerun()
        with p4:
            if st.button("🌯 Serve Shawarma!", use_container_width=True):
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 8)
                st.session_state.ny_last_action = "shawarma"
                st.session_state.ny_reaction_msg = f"🌯🔥 Midnight Shawarma unlocked! Extra garlic sauce, zero sharing... okay {YOUR_NAME} gets one bite! 😋"
                st.toast(st.session_state.ny_reaction_msg, icon="🌯", duration="long")
                st.rerun()
        with p5:
            if st.button("🍋 Lemon Flavour Chips!", use_container_width=True):
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 8)
                st.session_state.ny_last_action = "chips"
                st.session_state.ny_reaction_msg = f"🍋✨ CRUNCH! Nobody loves Lemon Flavour Chips like {GIRLFRIEND_NICKNAME}!"
                st.toast(st.session_state.ny_reaction_msg, icon="🍋", duration="long")
                st.rerun()

        # Row 2: Romantic Date Choices (changes poses, expressions & pops reactions)
        st.markdown(f"**💬 Romantic Date Moments for {GIRLFRIEND_NAME}:**")
        d1, d2, d3, d4 = st.columns(4)
        with d1:
            if st.button("🤗 Tight Midnight Hug", use_container_width=True):
                st.session_state.ny_last_action = "hug"
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 12)
                st.session_state.ny_hala_mood_reply = f"💖 {GIRLFRIEND_NAME}'s Reaction: She melts into your arms: 'Okay, I never want to let go of this hug!' 🥰"
                st.toast(st.session_state.ny_hala_mood_reply, icon="🤗", duration="long")
                st.rerun()
        with d2:
            if st.button("🎶 Dance Under Fireworks", use_container_width=True):
                st.session_state.ny_last_action = "song"
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 10)
                st.session_state.ny_hala_mood_reply = f"{GIRLFRIEND_NAME} smiles shyly while swaying with you: 'This is literally my favourite song now!' 💗"
                st.toast(st.session_state.ny_hala_mood_reply, icon="🎶", duration="long")
                st.rerun()
        with d3:
            if st.button("🎁 Open Secret Gift", use_container_width=True):
                st.session_state.ny_last_action = "gift"
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 12)
                st.session_state.ny_hala_mood_reply = f"🎁 {GIRLFRIEND_NAME}'s eyes sparkle: 'Wait—is this a voucher for unlimited dates + 100 kisses?! YES!!' 😍"
                st.toast(st.session_state.ny_hala_mood_reply, icon="🎁", duration="long")
                st.balloons()
                st.rerun()
        with d4:
            if st.button("🤫 Whisper Promise", use_container_width=True):
                st.session_state.ny_last_action = "whisper"
                st.session_state.ny_date_love = min(100, st.session_state.ny_date_love + 12)
                st.session_state.ny_hala_mood_reply = f"💘 {YOUR_NAME} whispers: 'In 2027, my favourite place to be will still be right beside you.' {GIRLFRIEND_NAME} blushes bright pink! 🌹"
                st.toast(st.session_state.ny_hala_mood_reply, icon="💘", duration="long")
                st.rerun()

        if st.session_state.ny_hala_mood_reply:
            st.markdown(f'<div class="hug-msg-box">{st.session_state.ny_hala_mood_reply}</div>', unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)
        play_optional_audio("new_year", show_placeholder=True)

        # LITTLE NEW YEAR SURPRISES — CLICK-TO-REVEAL CARDS
        st.markdown("---")
        st.markdown(
            "<div class='hero-box'><h2>💗 Little New Year Surprises for Hala</h2>"
            "<p>Choose a moment below. Tap a button to reveal your surprise.</p></div>",
            unsafe_allow_html=True,
        )
        surprises = [
            ("🌧️ Rain Kiss", "rain", "Raindrops on your cheeks… Rahul gently brushes them away and steals the softest kiss. Mwaahhh! 💋", "love", "blush"),
            ("🐨 Koala & Handsome Tree", "koala", "Koala Hala has attached herself to Handsome Tree Rahul. Detachment is not supported. Unlimited cuddles!", "happy", "excited"),
            ("🦟 Mosquito Bodyguard", "mosquito", "Official warning: mosquitoes must keep their distance. Hala is protected by her big man! 🛡️", "hero", "laugh"),
            ("🔥 Fireplace Date", "fire", "One cosy blanket, two hot chocolates and a date that feels a little less far away. ☕", "love", "shy"),
            ("🌯 Shawarma Date", "shawarma", "Extra-garlic shawarma, lemon chips and hot chocolate. Table for two—and one enormous real-life hug!", "happy", "excited"),
            ("☀️ Wake Up Beautiful", "morning", "Good morning, Hala! A forehead kiss, a warm hug and a reminder that you are loved. ☀️💗", "love", "blush"),
            ("💃 Slow Dance", "dance", "Rahul takes your hand and gently sways with you. No perfect steps needed. Just us. 🎶", "love", "shy"),
        ]
        face_map = {item[1]: (item[3], item[4]) for item in surprises}
        for row in range(0, len(surprises), 2):
            cards = st.columns(2, gap="medium")
            for card, item in zip(cards, surprises[row:row + 2]):
                title, key, message, r_expr, h_expr = item
                with card:
                    st.markdown(
                        f"<div class='kiss-letter' style='min-height:125px;text-align:center;padding:12px 10px 8px'>"
                        f"<h3 style='margin:2px 0 4px'>{title}</h3></div>",
                        unsafe_allow_html=True,
                    )
                    r_svg = get_human_avatar_svg("rahul", expression=r_expr, pose="lean_right", width=100, height=120)
                    h_svg = get_human_avatar_svg("hala", expression=h_expr, pose="lean_left", width=100, height=120)
                    render_avatar_pair_component(r_svg, h_svg, height=145)
                    # A reveal is a little digital letter. It stays visible for 25 seconds,
                    # then fades away inside its own component. The timestamp also prevents
                    # it from reappearing after an unrelated Streamlit rerun.
                    reveal_key = f"ny_surprise_until_{key}"
                    reveal_until = st.session_state.get(reveal_key, 0.0)
                    is_visible = time.time() < reveal_until
                    if st.button("💌 Open your letter" if not is_visible else "💗 Letter opened", key=f"ny_surprise_{key}", use_container_width=True, disabled=is_visible):
                        st.session_state[reveal_key] = time.time() + 25
                        st.rerun()
                    reveal_until = st.session_state.get(reveal_key, 0.0)
                    remaining = max(0, int(reveal_until - time.time()))
                    if remaining > 0:
                        rf, hf = face_map[key]
                        big_r = get_human_avatar_svg("rahul", expression=rf, pose="lean_right", width=112, height=132)
                        big_h = get_human_avatar_svg("hala", expression=hf, pose="lean_left", width=112, height=132)
                        pair_html = f"<div style='display:flex;justify-content:center;gap:8px;align-items:end'>{big_r}{big_h}</div>"
                        safe_message = (message.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
                        letter_html = f"""
                        <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
                        <style>
                          *{{box-sizing:border-box}} body{{margin:0;background:transparent;font-family:Arial,sans-serif}}
                          .letter{{position:relative;width:100%;max-width:440px;margin:5px auto;padding:16px 13px 16px;text-align:center;
                            border:2px solid #ec4899;border-radius:18px;background:linear-gradient(145deg,#fffdf8,#fff0f6);
                            box-shadow:0 8px 22px rgba(190,24,93,.15);animation:openLetter .55s ease-out both;overflow:hidden}}
                          .letter:before{{content:'✉';display:block;font-size:25px;margin-bottom:3px;animation:pop .6s ease-out}}
                          .message{{font-size:clamp(14px,3.5vw,16px);line-height:1.55;color:#701a3d;margin:10px auto;max-width:38ch;overflow-wrap:anywhere}}
                          .kiss{{font-size:clamp(18px,4vw,22px);letter-spacing:4px;animation:float 1.8s ease-in-out infinite}}
                          .timer{{font-size:11px;color:#9d174d;margin-top:8px}}
                          @keyframes openLetter{{from{{opacity:0;transform:translateY(12px) scale(.96)}}to{{opacity:1;transform:none}}}}
                          @keyframes pop{{0%{{transform:scale(.4) rotate(-15deg)}}70%{{transform:scale(1.2)}}100%{{transform:scale(1)}}}}
                          @keyframes float{{50%{{transform:translateY(-5px)}}}}
                          .gone{{animation:closeLetter .8s ease-in forwards}}
                          @keyframes closeLetter{{to{{opacity:0;transform:translateY(-12px) scale(.94)}}}}
                          @media(max-width:480px){{.letter{{padding:13px 10px 14px;border-radius:15px}}.message{{font-size:14px}}}}
                          @media(prefers-reduced-motion:reduce){{*,*:before{{animation:none!important}}}}
                        </style></head><body>
                          <div class='letter' id='letter'>
                            <div class='kiss'>💋 💗 😘</div><h3 style='margin:5px 0;color:#9d174d'>A little letter for Hala</h3>
                            {pair_html}<p class='message'>{safe_message}</p>
                            <div class='kiss'>💗 Mwaahhh! 💋</div>
                            <div class='timer'>This little letter will float away in <span id='seconds'>{remaining}</span>s</div>
                          </div>
                          <script>
                            let left={remaining}; const label=document.getElementById('seconds');
                            const box=document.getElementById('letter');
                            const tick=setInterval(()=>{{left--; if(label)label.textContent=Math.max(0,left);
                              if(left<=0){{clearInterval(tick);box.classList.add('gone');setTimeout(()=>{{box.style.display='none'}},850);}}
                            }},1000);
                          </script>
                        </body></html>"""
                        components.html(letter_html, height=455, scrolling=False)

        st.markdown("### 💌 Open-When Letters")
        letter_text = {
            "When you miss me 🥺": f"If I could, I'd cross every mile right now and wrap you in the longest hug. Distance can keep my arms away, but it cannot make me love you any less. I'm right here, Hala. — {YOUR_NAME} ❤️",
            "When you are tired 🌙": "Rest, breathe and be gentle with yourself. You deserve softness too. Sending you the warmest hug.",
            "When you are stressed 📚": "One thing at a time. I believe in you, and I am proud of your effort. Take a little break when you need it. ❤️",
            "When you need a smile 😊": "Your koala-hugging, hot-chocolate-delivering, mosquito-fighting handsome tree is thinking about you. 100 virtual kisses included. 💋",
            "When you want affection 💗": "Forehead kiss first, then a cheek kiss, then the tightest hug. Stay in my arms as long as you want.",
        }
        letter_col, compliment_col = st.columns(2)
        with letter_col:
            letter_choice = st.selectbox("Choose an envelope", list(letter_text), key="ny_letter_choice")
            if st.button("💋 Open letter with kisses", key="ny_sp_open_letter", use_container_width=True):
                st.session_state.ny_open_letter = letter_choice
                st.balloons()
                st.rerun()
            if st.session_state.get("ny_open_letter"):
                st.markdown(
                    f"<div class='kiss-letter' style='text-align:center'><div class='kiss-rain'>💋 💗 😘 💋 💗</div>"
                    f"<h3>A letter for Hala</h3><p>{letter_text[st.session_state.ny_open_letter]}</p>"
                    f"<div class='kiss-rain'>💗 Mwaahhh! 💋</div></div>",
                    unsafe_allow_html=True,
                )
        with compliment_col:
            compliments = [
                "Your smile deserves its own sunrise. ☀️",
                "You make ordinary conversations feel like my favourite part of the day. 💗",
                "I admire how you keep going, even when things feel difficult.",
                "Your laugh is one of my favourite sounds. 😊",
                "You make distance worth navigating because you are worth it. ❤️",
            ]
            if st.button("🎡 Spin a compliment", key="ny_sp_compliment", use_container_width=True):
                st.session_state.ny_compliment = random.choice(compliments)
            if st.session_state.get("ny_compliment"):
                st.markdown(f"<div class='reason-pill'>💖 {st.session_state.ny_compliment}</div>", unsafe_allow_html=True)

    # --------------------------------------------------------------------------
    # SUB-TAB 2: GAME 1 — CATCH THE 2027 SPARKS (SLOWER + SWEET SURPRISES)
    # --------------------------------------------------------------------------
    elif st.session_state.ny_subtab == "game1":
        st.subheader(f"✨ Catch the 2027 Sparks! — Starring {YOUR_NAME} & {GIRLFRIEND_NAME}")
        st.write(
            f"Move **{YOUR_NAME}** & **{GIRLFRIEND_NAME}** left and right (mouse, finger drag, arrow keys, or buttons) "
            f"to catch **🌯 Shawarma**, **🍋 Lemon Chips**, **☕ Hot Choco**, **💖 Hearts**, and **✨ 2027 Sparks**! "
            f"Watch out for the **💌 Sweet Surprise Letters** that suddenly float down for **+400 bonus points**!"
        )
        render_catch_2027_sparks_game()

    # --------------------------------------------------------------------------
    # SUB-TAB 3: GAME 2 — TIME-PORTAL RESCUE (INTERACTIVE 6-CHAPTER STORY GAME)
    # --------------------------------------------------------------------------
    elif st.session_state.ny_subtab == "game2":
        c_t1, c_t2 = st.columns([3, 1])
        with c_t1:
            st.subheader("🌀 Time-Portal Rescue: The 2027 Story Adventure!")
            st.caption(f"Play through all 6 chapters across the 2h 30m time gap until {GIRLFRIEND_NAME} enters 2027! Each choice changes your story stats: keep both Love and Awake energy high, collect the snack boosts, and look for the choice that helps you reach Hala before midnight.")
        with c_t2:
            if st.button("🔄 Restart Story Game", use_container_width=True):
                reset_portal_game()
                st.rerun()

        render_time_portal_game()

    # --------------------------------------------------------------------------
    # SUB-TAB 4: INTERACTIVE LANTERNS (LIGHT TOGETHER!) + ENVELOPES + WRAPPED
    # --------------------------------------------------------------------------
    elif st.session_state.ny_subtab == "lanterns":
        col_sky, col_env = st.columns([1.2, 1])

        with col_sky:
            st.subheader(f"🏮 Light a 2027 Lantern Together ({YOUR_NAME} & {GIRLFRIEND_NAME})")
            st.caption("Type a wish, click 'Light & Release Lantern Together!', and watch it spark between your hands and float into the sky!")
            render_sky_lanterns(st.session_state.ny_wishes, just_lit=st.session_state.ny_lantern_just_lit)
            st.session_state.ny_lantern_just_lit = False

            st.caption(f"✨ {len(st.session_state.ny_wishes)} wish(es) released into your shared 2027 sky")
            st.markdown("**Need a little inspiration?** Choose a wish to personalise:")
            wish_ideas = ["More real hugs and less distance 🤗", "A cosy hot-chocolate date together ☕", "A shawarma and lemon-chips adventure 🌯🍋", "A year full of patience, laughter and kindness 💗"]
            idea_cols = st.columns(2)
            for idx, idea in enumerate(wish_ideas):
                with idea_cols[idx % 2]:
                    if st.button(idea, key=f"ny_wish_idea_{idx}", use_container_width=True):
                        st.session_state.ny_wish_draft = idea
            wish_input = st.text_input(f"Write your 2027 wish here, {GIRLFRIEND_NICKNAME}:", value=st.session_state.get("ny_wish_draft", ""), placeholder="e.g., Hot chocolate & endless hugs with Rahul soon! ❤️", key="ny_wish_input")
            wl1, wl2 = st.columns(2)
            with wl1:
                if st.button("🔥 Light & Release Lantern Together!", use_container_width=True, type="primary"):
                    if wish_input.strip():
                        st.session_state.ny_wishes.append(wish_input.strip()[:45])
                        st.session_state.ny_lantern_just_lit = True
                        st.balloons()
                        st.rerun()
            with wl2:
                if st.button("✨ Light a Surprise Wish Together!", use_container_width=True):
                    presets = [
                        "Endless lemon chips & cuddles 🍋❤️",
                        "Shawarma & Hot Chocolate date! 🌯☕",
                        "Never-ending hug in 2027! 🤗",
                        f"{YOUR_NAME} + {GIRLFRIEND_NAME} forever 💖",
                    ]
                    st.session_state.ny_wishes.append(random.choice(presets))
                    st.session_state.ny_lantern_just_lit = True
                    st.balloons()
                    st.rerun()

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

# ==============================================================================

