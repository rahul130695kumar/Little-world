import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# PAGE CONFIGURATION
# ==============================================================================
st.set_page_config(
    page_title="Hala's Hug Collection 💗",
    page_icon="🧸",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# 🛠️ PERSONALIZE THIS SECTION FOR HALA
# ==============================================================================
GIRLFRIEND_NAME = "Hala"
YOUR_NAME = "Rahul"

# Customize the 3 questions to unlock Secret Hug #8 (answers are checked lowercase)
QUIZ_QUESTIONS = [
    {
        "question": "1. Who loves the other person a tiny bit more? 😉",
        "options": ["Hala", "Rahul", "Both equally (trick question!)"],
        "answer": "Rahul",
    },
    {
        "question": "2. What is my favorite nickname for you?",
        "placeholder": "Type it here (e.g., sweetheart)...",
        "answer": "sweetheart",  # <-- Change to her real nickname!
    },
    {
        "question": "3. What is the one thing I can never resist doing when I see you?",
        "options": ["Hugging you forever", "Stealing your snacks", "Both!"],
        "answer": "Hugging you forever",
    },
]

# Customize the Jar of Reasons Why I Love You
REASONS_I_LOVE_YOU = [
    "The way your smile instantly makes my worst days disappear.",
    "How safe and calm I feel whenever I'm talking to you.",
    "Your cute laugh—honestly my favorite sound in the world.",
    "How strong, kind, and caring you are even when things get tough.",
    "The way you look at me like I'm the only person in the room.",
    "Because even from miles away, you still feel like home.",
    "Every little inside joke only the two of us understand.",
    "Because you're Hala, and nobody else could ever compare.",
]

# Instant Smile Notes (for the Instant Smile Machine & Bonus Smile pops!)
INSTANT_SMILE_NOTES = [
    f"📰 Breaking News: {GIRLFRIEND_NAME}'s smile has officially been declared the cutest thing on the planet!",
    f"📈 Fun Fact: Thinking about you instantly upgrades {YOUR_NAME}'s mood by 1000%.",
    f"🔔 Notification Check: You are literally my favorite person to see on my screen.",
    f"⚠️ Warning: Extreme levels of hugs and forehead kisses waiting for you next time we meet!",
    f"☀️ Little Reminder: Even on your quietest days, you make my world so much brighter.",
    f"🏆 Award Unlocked: Best Girlfriend in the Universe goes to... {GIRLFRIEND_NAME}! (No competition allowed.)",
    f"🧸 Secret: If hugs could travel through Wi-Fi, your phone would be vibrating non-stop right now.",
]

# Hidden Easter Egg Love Letter (revealed when she clicks the secret footer sparkle 3 times)
SECRET_LOVE_LETTER = f"""
My dearest {GIRLFRIEND_NAME},<br><br>
You found the hidden letter! I made this little corner of the internet just for you, 
so that whenever I'm not physically right next to you, you never have to doubt how loved you are.<br><br>
Every hug in here is a promise for a real one the very next time I hold you.<br><br>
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
        "night_vibe": True,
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
                "Every button, every teddy, and every goofy line on this page is just my way of wrapping my arms around you from afar. "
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
        "night_vibe": False,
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
        "surprise_title": f"🎀 Golden Smile Guarantee for {GIRLFRIEND_NAME}",
        "surprise_message": (
            f"You officially have a <b>Lifetime Supply of {YOUR_NAME} Cheering For You!</b> 🎉<br><br>"
            f"Bad day? Tell me. Good day? Tell me first. Random thought at 2 AM? Tell me anyway. "
            f"I'm always in your corner, sweetheart. 💕"
        ),
    },
    "argue_in_jungle": {
        "type": "arcade",
        "title": "🕹️ Scenario 3: Argue in Jungle (Arcade Game)",
        "subtitle": "Lost in the wild, arguing over directions, surviving together & falling in love! 🌴❤️",
        "night_vibe": True,
    },
}

# Optional Voice Notes: If you create an "audio/" folder and add .mp3/.wav files
# named after the hug IDs (e.g., audio/miss_you.mp3), they will automatically appear!
AUDIO_FILES = {
    "miss_you": "audio/miss_you.mp3",
    "never_ending": "audio/never_ending.mp3",
    "forehead_kiss": "audio/forehead_kiss.mp3",
    "tightest": "audio/tightest.mp3",
    "bad_day": "audio/bad_day.mp3",
    "surprise": "audio/surprise.mp3",
    "goodnight": "audio/goodnight.mp3",
}


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def get_ist_hour():
    ist = timezone(timedelta(hours=5, minutes=30))
    return datetime.now(ist).hour


def play_optional_audio(hug_id: str):
    path_str = AUDIO_FILES.get(hug_id, "")
    if path_str and Path(path_str).exists():
        st.caption(f"🎙️ Voice message from {YOUR_NAME}:")
        st.audio(path_str)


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


# ==============================================================================
# SESSION STATE INITIALIZATION
# ==============================================================================
defaults = {
    "active_view": "menu",  # 'menu', 'hug', 'stories', 'quiz', 'vouchers'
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
    # Stories & Surprises state keys
    "selected_scenario": None,
    "story_step": 0,
    "story_surprise_opened": False,
    "completed_stories": set(),
    "chapter_guess": None,
    "instant_smile": None,
    "bonus_smile_note": None,
    # Argue in Jungle Arcade state keys
    "jungle_stage": 1,
    "jungle_love": 75,
    "jungle_hp": 100,
    "jungle_log": "",
    "jungle_argued": False,
    "jungle_survived_tasks": set(),
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ==============================================================================
# CUSTOM CSS STYLING
# ==============================================================================
active_scenario_night = (
    st.session_state.active_view == "stories"
    and st.session_state.selected_scenario in SCENARIOS
    and SCENARIOS[st.session_state.selected_scenario].get("night_vibe", False)
)

is_night_vibe = (
    st.session_state.selected_hug == "goodnight"
    or st.session_state.mood == "Sleepy 🌙"
    or active_scenario_night
)

bg_gradient = (
    "linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #2b1d3d 100%)"
    if is_night_vibe
    else "linear-gradient(135deg, #fff0f5 0%, #ffe4ec 50%, #fff7f9 100%)"
)
text_color = "#fce4ec" if is_night_vibe else "#4a2c3a"
card_bg = "rgba(255, 255, 255, 0.08)" if is_night_vibe else "rgba(255, 255, 255, 0.85)"
card_border = "rgba(255, 182, 193, 0.35)" if is_night_vibe else "#ffc2d1"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@500;600;700&display=swap');

    .stApp {{
        background: {bg_gradient};
        color: {text_color};
        font-family: 'Quicksand', sans-serif;
    }}

    h1, h2, h3, h4, p, span, label, div {{
        font-family: 'Quicksand', sans-serif;
    }}

    .hero-box {{
        background: {card_bg};
        border: 2px solid {card_border};
        border-radius: 24px;
        padding: 22px;
        text-align: center;
        box-shadow: 0 10px 30px rgba(255, 105, 135, 0.12);
        margin-bottom: 18px;
    }}

    .hug-msg-box {{
        background: {card_bg};
        border-left: 6px solid #ff5c8a;
        border-radius: 16px;
        padding: 18px 22px;
        font-size: 1.12rem;
        line-height: 1.6;
        box-shadow: 0 6px 20px rgba(255, 92, 138, 0.12);
        margin: 14px 0;
    }}

    .story-card {{
        background: {card_bg};
        border: 2px solid {card_border};
        border-radius: 20px;
        padding: 22px 24px;
        font-size: 1.06rem;
        line-height: 1.75;
        box-shadow: 0 8px 24px rgba(255, 92, 138, 0.14);
        margin: 14px 0;
    }}

    .arcade-hud {{
        background: rgba(15, 23, 42, 0.85);
        border: 2px solid #00f5d4;
        border-radius: 16px;
        padding: 12px 16px;
        margin-bottom: 12px;
        color: #f8fafc;
        box-shadow: 0 0 16px rgba(0, 245, 212, 0.25);
    }}

    .reason-pill {{
        background: linear-gradient(90deg, #ff758f, #ff8fa3);
        color: white;
        padding: 16px 20px;
        border-radius: 18px;
        font-weight: 600;
        text-align: center;
        margin: 12px 0;
        box-shadow: 0 6px 15px rgba(255, 117, 143, 0.3);
    }}

    div.stButton > button {{
        border-radius: 16px;
        font-weight: 700;
        border: 2px solid #ffb3c6;
        transition: all 0.2s ease;
        padding: 0.55rem 1rem;
    }}

    div.stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(255, 92, 138, 0.25);
        border-color: #ff4d79;
    }}

    .badge-pill {{
        display: inline-block;
        background: #ff4d79;
        color: white;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        margin: 4px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# ANIMATED SVG/HTML SCENE GENERATOR
# ==============================================================================
def get_rahul_shirt_colors():
    outfit = st.session_state.teddy_outfit
    if outfit == "Rahul's Hoodie":
        return "#4a6fa5", "#355070"  # cozy navy hoodie
    elif outfit == "Cozy Pajamas":
        return "#8ecae6", "#219ebc"  # soft blue PJs
    return "#c68b59", "#a96e40"      # classic teddy fur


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
      <circle cx="28" cy="28" r="11" fill="{fur}"/>
      <circle cx="28" cy="28" r="6" fill="{muzzle}"/>
      <circle cx="72" cy="28" r="11" fill="{fur}"/>
      <circle cx="72" cy="28" r="6" fill="{muzzle}"/>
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
      body {
        margin: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        background: transparent;
        font-family: 'Courier New', monospace;
        overflow: hidden;
      }
      .cabinet {
        width: 100%;
        max-width: 450px;
        height: 265px;
        border-radius: 18px;
        border: 4px solid #00f5d4;
        position: relative;
        overflow: hidden;
        box-shadow: 0 0 22px rgba(0, 245, 212, 0.3);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-between;
        padding: 10px 0 12px 0;
        box-sizing: border-box;
      }
      .topbar {
        width: 92%;
        display: flex;
        justify-content: space-between;
        font-size: 11px;
        font-weight: 700;
        color: #fef08a;
        text-shadow: 1px 1px 0 #000;
        z-index: 5;
      }
      .ground {
        position: absolute;
        bottom: 0;
        width: 100%;
        height: 36px;
        background: #1b4332;
        border-top: 3px solid #40916c;
        z-index: 1;
      }
      @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-6px); }
      }
      @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-4px); }
        75% { transform: translateX(4px); }
      }
      @keyframes floatUp {
        0% { transform: translateY(10px) scale(0.7); opacity: 0; }
        30% { opacity: 1; }
        100% { transform: translateY(-110px) scale(1.25); opacity: 0; }
      }
      @keyframes flicker {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.14); }
      }
      .heart {
        position: absolute;
        font-size: 18px;
        animation: floatUp 2.6s infinite ease-in;
        z-index: 6;
      }
      .bubble {
        background: white;
        color: #111827;
        padding: 4px 8px;
        border-radius: 10px;
        font-size: 10px;
        font-weight: 700;
        border: 2px solid #111827;
        margin-bottom: -4px;
      }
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
        center = f"""
        <div style="z-index:4; display:flex; align-items:flex-end; gap:18px; animation: bounce 1.8s infinite;">
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble">Where are we?! 🧭❓</div>
            {rahul_teddy}
          </div>
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble">Did you lose the path?! 🌴</div>
            {hala_teddy}
          </div>
        </div>
        """
        banner = "STAGE 1: LOST IN THE JUNGLE!"

    elif stage == 2:
        bg = "linear-gradient(180deg, #3b1d2a 0%, #1f2937 80%)"
        center = f"""
        <div style="z-index:4; display:flex; align-items:flex-end; gap:10px; animation: shake 0.6s infinite;">
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble" style="background:#fef08a;">Left was RIGHT! 💢</div>
            {rahul_teddy}
          </div>
          <div style="font-size:28px; margin-bottom:54px;">⚡</div>
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble" style="background:#fbcfe8;">You held it upside down! 😤</div>
            {hala_teddy}
          </div>
        </div>
        """
        banner = "STAGE 2: CUTE ARGUMENT IN PROGRESS!"

    elif stage == 3:
        bg = "linear-gradient(180deg, #0f172a 0%, #1b4332 85%)"
        fire_html = '<div style="font-size:38px; animation: flicker 0.7s infinite; margin-bottom:8px;">🔥</div>' if fire_lit else '<div style="font-size:26px; margin-bottom:16px;">🔦❓</div>'
        center = f"""
        <div style="z-index:4; display:flex; align-items:flex-end; gap:4px; animation: bounce 2s infinite;">
          <div>{rahul_teddy}</div>
          {fire_html}
          <div>{hala_teddy}</div>
        </div>
        """
        banner = "STAGE 3: CO-OP SURVIVAL MODE!"

    elif stage == 4:
        bg = "linear-gradient(180deg, #0f172a 0%, #311042 75%, #1b4332 100%)"
        center = f"""
        <div style="position:absolute; top:38px; color:#fbcfe8; font-size:12px; font-weight:700;">✨ Under the Jungle Stars ✨</div>
        <div style="z-index:4; display:flex; align-items:flex-end; animation: bounce 2s infinite;">
          <div style="margin-right:-14px;">{rahul_teddy}</div>
          <div style="font-size:34px; animation: flicker 0.8s infinite; z-index:5;">🔥</div>
          <div style="margin-left:-14px;">{hala_teddy}</div>
        </div>
        """
        banner = "STAGE 4: CAMPFIRE PEACE & LOVE"

    else:  # Stage 5 Victory!
        bg = "linear-gradient(135deg, #ff4d79 0%, #7b2cbf 50%, #2d6a4f 100%)"
        hearts = "".join(
            f'<div class="heart" style="left:{10 + i*14}%; bottom:24px; animation-delay:{i*0.35}s;">{"💖" if i%2==0 else "❤️"}</div>'
            for i in range(6)
        )
        center = f"""
        {hearts}
        <div style="z-index:5; background:rgba(0,0,0,0.55); color:#fef08a; padding:4px 12px; border-radius:10px; font-size:13px; font-weight:700; margin-top:4px;">
          🏆 SURVIVED & FELL IN LOVE! 🏆
        </div>
        <div style="z-index:4; display:flex; align-items:flex-end; animation: bounce 1.2s infinite;">
          <div style="margin-right:-24px; z-index:3;">{rahul_teddy}</div>
          <div style="margin-left:-24px;">{hala_teddy}</div>
        </div>
        """
        banner = "HIGH SCORE: INFINITE LOVE!"

    html = f"""
    {arcade_css}
    <div class="cabinet" style="background: {bg};">
      <div class="topbar">
        <span>P1: {GIRLFRIEND_NAME.upper()}</span>
        <span>{banner}</span>
        <span>P2: {YOUR_NAME.upper()}</span>
      </div>
      {trees_bg}
      {center}
      <div class="ground"></div>
    </div>
    """
    components.html(html, height=275)


def render_story_surprise_animation(night_mode=True):
    shirt_main, shirt_accent = get_rahul_shirt_colors()
    rahul_teddy = get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt=shirt_main, accent=shirt_accent)
    hala_teddy = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True)

    stars_html = "".join(
        f'<div style="position:absolute; top:{10 + (i*19)%60}px; left:{8 + i*11}%; font-size:14px; animation: twinkle {1.4 + (i%3)*0.5}s infinite;">{"✨" if night_mode else "🌸"}</div>'
        for i in range(8)
    )
    hearts_html = "".join(
        f'<div class="heart" style="left:{15 + i*14}%; bottom:10px; animation-delay:{i*0.45}s;">{"💖" if i%2==0 else "💗"}</div>'
        for i in range(6)
    )

    stage_bg = (
        "linear-gradient(180deg, #1b1464 0%, #5b247a 60%, #ff758f 100%)"
        if night_mode
        else "linear-gradient(180deg, #ffd6e0 0%, #ff8fa3 100%)"
    )
    top_label = "Wish Granted Under the Stars ✨" if night_mode else f"Sending Endless Smiles to {GIRLFRIEND_NAME} 🌸"
    bottom_label = f"Always missing you, {GIRLFRIEND_NAME} 💗" if night_mode else f"You mean the world to me, {GIRLFRIEND_NAME} 💖"
    sky_icon = "🌙" if night_mode else "☀️"

    html = f"""
    <style>
      body {{
        margin: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        background: transparent;
        font-family: 'Quicksand', sans-serif;
        overflow: hidden;
      }}
      .stage {{
        width: 100%;
        max-width: 440px;
        height: 250px;
        border-radius: 22px;
        position: relative;
        overflow: hidden;
        background: {stage_bg};
        box-shadow: 0 10px 28px rgba(255, 92, 138, 0.25);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
      }}
      @keyframes floatUp {{
        0% {{ transform: translateY(20px) scale(0.7); opacity: 0; }}
        30% {{ opacity: 1; }}
        100% {{ transform: translateY(-130px) scale(1.25); opacity: 0; }}
      }}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.3; transform: scale(0.8); }}
        50% {{ opacity: 1; transform: scale(1.25); }}
      }}
      @keyframes gentleBounce {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-7px); }}
      }}
      .heart {{
        position: absolute;
        font-size: 20px;
        animation: floatUp 3s infinite ease-in;
        pointer-events: none;
      }}
    </style>
    <div class="stage">
      {stars_html}
      {hearts_html}
      <div style="position:absolute; top:14px; right:24px; font-size:32px;">{sky_icon}</div>
      <div style="position:absolute; top:18px; color:#ffffff; font-weight:700; font-size:14px; text-shadow:0 2px 6px rgba(0,0,0,0.2);">
        {top_label}
      </div>
      <div style="display:flex; align-items:center; animation: gentleBounce 1.8s infinite; margin-top:26px;">
        <div style="margin-right:-24px; z-index:2;">{rahul_teddy}</div>
        <div style="font-size:26px; z-index:3; margin:0 -8px;">💌</div>
        <div style="margin-left:-24px;">{hala_teddy}</div>
      </div>
      <div style="color:white; font-weight:700; font-size:13px; text-shadow:0 2px 4px rgba(0,0,0,0.25);">
        {bottom_label}
      </div>
    </div>
    """
    components.html(html, height=260)


def render_hug_animation(hug_id: str):
    shirt_main, shirt_accent = get_rahul_shirt_colors()

    common_css = """
    <style>
      body {
        margin: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        background: transparent;
        font-family: 'Quicksand', sans-serif;
        overflow: hidden;
      }
      .stage {
        width: 100%;
        max-width: 440px;
        height: 250px;
        border-radius: 22px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 10px 25px rgba(255, 92, 138, 0.18);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
      }
      @keyframes floatUp {
        0% { transform: translateY(20px) scale(0.7); opacity: 0; }
        30% { opacity: 1; }
        100% { transform: translateY(-130px) scale(1.25); opacity: 0; }
      }
      @keyframes openArms {
        0%, 100% { transform: scale(1) rotate(0deg); }
        50% { transform: scale(1.08) rotate(-2deg); }
      }
      @keyframes gentleBounce {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-7px); }
      }
      @keyframes squeezePulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.09); }
      }
      @keyframes runLeft {
        0% { transform: translateX(-85px); }
        100% { transform: translateX(-14px); }
      }
      @keyframes runRight {
        0% { transform: translateX(85px); }
        100% { transform: translateX(14px); }
      }
      @keyframes approachKiss {
        0% { transform: translateX(-60px); }
        60% { transform: translateX(-12px); }
        80% { transform: translateX(-8px) rotate(6deg); }
        100% { transform: translateX(-12px) rotate(0deg); }
      }
      @keyframes kissPop {
        0%, 50% { opacity: 0; transform: scale(0.3); }
        75% { opacity: 1; transform: scale(1.3); }
        100% { opacity: 0; transform: scale(1.6) translateY(-18px); }
      }
      @keyframes rainFall {
        0% { transform: translateY(-30px); opacity: 0.9; }
        100% { transform: translateY(260px); opacity: 0; }
      }
      @keyframes twinkle {
        0%, 100% { opacity: 0.3; transform: scale(0.8); }
        50% { opacity: 1; transform: scale(1.2); }
      }
      .heart {
        position: absolute;
        font-size: 20px;
        animation: floatUp 3s infinite ease-in;
        pointer-events: none;
      }
      .raindrop {
        position: absolute;
        width: 3px;
        height: 16px;
        background: #74b9ff;
        border-radius: 4px;
        animation: rainFall 1.1s linear infinite;
      }
    </style>
    """

    rahul_teddy = get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt=shirt_main, accent=shirt_accent)
    hala_teddy = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True)

    hearts_html = "".join(
        f'<div class="heart" style="left:{10 + i*12}%; bottom:10px; animation-delay:{i*0.4}s;">{"💗" if i%2==0 else "💖"}</div>'
        for i in range(8)
    )

    if hug_id == "miss_you":
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffc2d1);">
          {hearts_html}
          <div style="animation: openArms 1.8s infinite ease-in-out;">
            <svg viewBox="0 0 130 120" width="150" height="140">
              <circle cx="43" cy="28" r="11" fill="#c68b59"/><circle cx="43" cy="28" r="6" fill="#f3d5b5"/>
              <circle cx="87" cy="28" r="11" fill="#c68b59"/><circle cx="87" cy="28" r="6" fill="#f3d5b5"/>
              <ellipse cx="20" cy="70" rx="18" ry="9" transform="rotate(-22 20 70)" fill="#c68b59"/>
              <ellipse cx="110" cy="70" rx="18" ry="9" transform="rotate(22 110 70)" fill="#c68b59"/>
              <ellipse cx="65" cy="84" rx="23" ry="24" fill="{shirt_main}"/>
              <ellipse cx="51" cy="105" rx="9" ry="6" fill="#c68b59"/>
              <ellipse cx="79" cy="105" rx="9" ry="6" fill="#c68b59"/>
              <circle cx="65" cy="46" r="25" fill="#c68b59"/>
              <ellipse cx="65" cy="53" rx="12" ry="9" fill="#f3d5b5"/>
              <circle cx="48" cy="52" r="4.5" fill="#ff8fa3" opacity="0.65"/>
              <circle cx="82" cy="52" r="4.5" fill="#ff8fa3" opacity="0.65"/>
              <ellipse cx="65" cy="49" rx="4" ry="3" fill="#3d2314"/>
              <circle cx="55" cy="45" r="3.5" fill="#2d1a10"/><circle cx="75" cy="45" r="3.5" fill="#2d1a10"/>
              <path d="M60 55 Q65 60 70 55" stroke="#3d2314" stroke-width="2.2" fill="none" stroke-linecap="round"/>
            </svg>
          </div>
          <div style="color:#800f2f; font-weight:700; font-size:14px;">Arms wide open for you, {GIRLFRIEND_NAME} 🤗</div>
        </div>
        """
        components.html(html, height=260)

    elif hug_id == "never_ending":
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #fff0f3, #ffccd5);">
          {hearts_html}
          <div id="timer" style="position:absolute; top:12px; background:#ff4d79; color:white; padding:4px 14px; border-radius:20px; font-weight:700; font-size:13px;">
            Hugging for: 00:00 ♾️
          </div>
          <div style="display:flex; align-items:center; animation: squeezePulse 1.5s infinite ease-in-out; margin-top:16px;">
            <div style="margin-right:-28px; z-index:2;">{rahul_teddy}</div>
            <div style="margin-left:-28px;">{hala_teddy}</div>
          </div>
          <button id="runawayBtn" style="position:absolute; bottom:12px; padding:6px 14px; border-radius:14px; border:none; background:#fff; color:#ff4d79; font-weight:700; cursor:pointer; box-shadow:0 3px 8px rgba(0,0,0,0.12);">
            Release Hug ❌
          </button>
        </div>
        <script>
          let sec = 0;
          setInterval(() => {{
            sec++;
            let m = String(Math.floor(sec/60)).padStart(2,'0');
            let s = String(sec%60).padStart(2,'0');
            document.getElementById('timer').innerText = `Hugging for: ${{m}}:${{s}} ♾️`;
          }}, 1000);

          const btn = document.getElementById('runawayBtn');
          function dodge() {{
            const x = Math.random() * 240 + 20;
            const y = Math.random() * 170 + 35;
            btn.style.left = x + 'px';
            btn.style.top = y + 'px';
            btn.style.bottom = 'auto';
            btn.innerText = "Nice try! No escape 😜";
          }}
          btn.addEventListener('mouseover', dodge);
          btn.addEventListener('touchstart', (e) => {{ e.preventDefault(); dodge(); }});
          btn.addEventListener('click', dodge);
        </script>
        """
        components.html(html, height=260)

    elif hug_id == "forehead_kiss":
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #fff5f8, #ffd6e0);">
          {hearts_html}
          <div style="display:flex; align-items:center; justify-content:center; margin-top:20px;">
            <div style="animation: approachKiss 3s infinite ease-in-out; margin-right:-24px; z-index:2;">{rahul_teddy}</div>
            <div style="position:relative;">
              <div style="position:absolute; top:-8px; left:24px; font-size:24px; animation: kissPop 3s infinite;">💋✨</div>
              {hala_teddy}
            </div>
          </div>
          <div style="color:#800f2f; font-weight:700; font-size:14px;">*Mwah!* Soft forehead kiss 😘</div>
        </div>
        """
        components.html(html, height=260)

    elif hug_id == "tightest":
        power = st.session_state.squeeze_power
        if power >= 100:
            html = f"""
            {common_css}
            <div class="stage" style="background: radial-gradient(circle, #ffccd5, #ff758f);">
              {hearts_html}
              <div style="position:absolute; top:14px; font-size:24px;">💥❤️💖💗💥</div>
              <div style="display:flex; align-items:center; animation: squeezePulse 0.7s infinite;">
                <div style="animation: runLeft 0.8s forwards; z-index:2;">{rahul_teddy}</div>
                <div style="animation: runRight 0.8s forwards;">{hala_teddy}</div>
              </div>
              <div style="color:white; font-weight:700; font-size:15px; text-shadow:0 2px 4px rgba(0,0,0,0.2);">
                MAXIMUM HUG POWER REACHED! ({power}%) 🥰
              </div>
            </div>
            """
        else:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #fff0f3, #ffe5ec);">
              <div style="display:flex; align-items:center; justify-content:space-between; width:80%;">
                <div>{rahul_teddy}</div>
                <div style="font-size:28px; animation: gentleBounce 1s infinite;">⚡💗⚡</div>
                <div>{hala_teddy}</div>
              </div>
              <div style="color:#a4133c; font-weight:700; font-size:14px;">
                Tap "SQUEEZE HARDER!" below to bring them together! ({power}%)
              </div>
            </div>
            """
        components.html(html, height=260)

    elif hug_id == "bad_day":
        if not st.session_state.umbrella_called:
            sad_hala = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True, sad=True)
            rain_html = "".join(
                f'<div class="raindrop" style="left:{5 + i*6}%; animation-delay:{(i%5)*0.22}s;"></div>'
                for i in range(16)
            )
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #636e72, #b2bec3);">
              {rain_html}
              <div style="animation: gentleBounce 2s infinite;">{sad_hala}</div>
              <div style="color:white; font-weight:700; font-size:14px;">It's raining... Call Rahul's teddy! 🌧️</div>
            </div>
            """
        else:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffb3c6);">
              {hearts_html}
              <div style="font-size:44px; margin-bottom:-24px; z-index:3;">☂️</div>
              <div style="display:flex; align-items:center; animation: gentleBounce 1.8s infinite;">
                <div style="margin-right:-24px; z-index:2;">{rahul_teddy}</div>
                <div style="margin-left:-24px;">{hala_teddy}</div>
              </div>
              <div style="color:#800f2f; font-weight:700; font-size:14px;">Rain turned into pink hearts just for you 💕</div>
            </div>
            """
        components.html(html, height=260)

    elif hug_id == "surprise":
        if not st.session_state.gift_opened:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #fff0f5, #ffd6e0);">
              <div style="font-size:88px; animation: squeezePulse 1.1s infinite;">🎁</div>
              <div style="color:#c9184a; font-weight:700; font-size:15px;">Special Delivery for {GIRLFRIEND_NAME}! Click OPEN below ✨</div>
            </div>
            """
            components.html(html, height=260)
        else:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffccd5); height:300px;">
              {hearts_html}
              <div style="display:flex; align-items:center; animation: gentleBounce 1.5s infinite; margin-top:-6px;">
                <div style="margin-right:-24px; z-index:2;">{rahul_teddy}</div>
                <div style="margin-left:-24px;">{hala_teddy}</div>
              </div>
              <div style="position:relative; width:280px; height:64px; border-radius:14px; overflow:hidden; box-shadow:0 4px 12px rgba(0,0,0,0.15); margin-top:4px; background:white; display:flex; align-items:center; justify-content:center;">
                <div style="font-size:13px; font-weight:700; color:#c9184a; text-align:center; padding:6px;">
                  🎟️ BONUS: 1 Million Free Hugs + Ice Cream Date! ❤️
                </div>
                <canvas id="scratch" width="280" height="64" style="position:absolute; top:0; left:0; cursor:pointer;"></canvas>
              </div>
            </div>
            <script>
              const canvas = document.getElementById('scratch');
              const ctx = canvas.getContext('2d');
              ctx.fillStyle = '#ff758f';
              ctx.fillRect(0, 0, 280, 64);
              ctx.fillStyle = '#ffffff';
              ctx.font = 'bold 14px Quicksand, sans-serif';
              ctx.textAlign = 'center';
              ctx.fillText('✨ SCRATCH HERE FOR BONUS! ✨', 140, 37);

              let drawing = false;
              function scratchAt(x, y) {{
                ctx.globalCompositeOperation = 'destination-out';
                ctx.beginPath();
                ctx.arc(x, y, 16, 0, Math.PI * 2);
                ctx.fill();
              }}
              canvas.addEventListener('mousedown', () => drawing = true);
              canvas.addEventListener('mouseup', () => drawing = false);
              canvas.addEventListener('mousemove', (e) => {{
                if (!drawing) return;
                const r = canvas.getBoundingClientRect();
                scratchAt(e.clientX - r.left, e.clientY - r.top);
              }});
              canvas.addEventListener('touchmove', (e) => {{
                e.preventDefault();
                const r = canvas.getBoundingClientRect();
                const t = e.touches[0];
                scratchAt(t.clientX - r.left, t.clientY - r.top);
              }});
            </script>
            """
            components.html(html, height=310)

    elif hug_id == "goodnight":
        sleep_rahul = get_teddy_svg(fur="#c68b59", muzzle="#f3d5b5", shirt=shirt_main, accent=shirt_accent, sleeping=True)
        sleep_hala = get_teddy_svg(fur="#e0a97d", muzzle="#fae1dd", shirt="#ff758f", accent="#ffb3c6", bow=True, sleeping=True)
        stars_html = "".join(
            f'<div style="position:absolute; top:{12 + (i*17)%55}px; left:{10 + i*13}%; font-size:14px; animation: twinkle {1.5 + (i%3)*0.5}s infinite;">✨</div>'
            for i in range(7)
        )
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #0f172a, #311042);">
          {stars_html}
          <div style="position:absolute; top:14px; right:24px; font-size:34px;">🌙</div>
          <div style="position:absolute; top:38px; left:40px; color:#fbcfe8; font-size:15px; animation: gentleBounce 2s infinite;">Zzz... 💕</div>
          <div style="display:flex; align-items:center; margin-top:26px;">
            <div style="margin-right:-24px; z-index:2;">{sleep_rahul}</div>
            <div style="margin-left:-24px;">{sleep_hala}</div>
          </div>
          <div style="width:210px; height:52px; margin-top:-42px; z-index:4; background:linear-gradient(90deg, #ff758f, #c77dff); border-radius:20px 20px 10px 10px; border-top:5px solid #ffe5ec; display:flex; align-items:center; justify-content:center; color:white; font-weight:700; font-size:12px;">
            Sweet Dreams, {GIRLFRIEND_NAME} 💤
          </div>
        </div>
        """
        components.html(html, height=260)

    elif hug_id == "secret_vip":
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(135deg, #ff758f, #c77dff);">
          {hearts_html}
          <div style="position:absolute; top:10px; font-size:22px;">👑 SECRET VIP HUG UNLOCKED 👑</div>
          <div style="display:flex; align-items:center; animation: squeezePulse 1.4s infinite; margin-top:16px;">
            <div style="margin-right:-26px; z-index:2;">{rahul_teddy}</div>
            <div style="margin-left:-26px;">{hala_teddy}</div>
          </div>
          <div style="color:white; font-weight:700; font-size:14px;">Forever & Always, {YOUR_NAME} + {GIRLFRIEND_NAME} 💍</div>
        </div>
        """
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

    # Retro Arcade HUD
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

    # STAGE 1: ENTERING & GETTING LOST
    if stage == 1:
        st.markdown(
            f"""
            <div class="story-card">
                <b>🌴 LEVEL 1: Lost in the Wild!</b><br><br>
                {YOUR_NAME} promised {GIRLFRIEND_NAME} a "super easy 15-minute scenic jungle walk."<br>
                Fast forward two hours: the trail is gone, the trees look identical in every direction, and {YOUR_NAME}'s compass is spinning like a fidget spinner.<br><br>
                <b>Choose your opening move, Player 1 ({GIRLFRIEND_NAME}):</b>
            </div>
            """,
            unsafe_allow_html=True,
        )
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
                st.session_state.jungle_log = f"You both followed the butterflies right into a giant bush. Now you're EVEN MORE lost! 😂"
                st.rerun()

    # STAGE 2: CUTE ARGUMENT
    elif stage == 2:
        if st.session_state.jungle_log:
            st.info(st.session_state.jungle_log)

        st.markdown(
            f"""
            <div class="story-card">
                <b>⚡ LEVEL 2: The Great Jungle Argument!</b><br><br>
                Your feet hurt, a tiny mosquito just buzzed past your ear, and {YOUR_NAME} keeps insisting he <i>"knows a shortcut."</i><br>
                Time to settle this! Pick an arcade argue move:
            </div>
            """,
            unsafe_allow_html=True,
        )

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
                st.session_state.jungle_log = f"⚡ {YOUR_NAME}: 'Okay okay, don't give me that cute angry face, I'm trying to concentrate!' 🥺"
                st.rerun()
        with a3:
            if st.button("🤭 Try Not to Laugh", use_container_width=True):
                st.session_state.jungle_love = min(90, love + 5)
                st.session_state.jungle_argued = True
                st.session_state.jungle_log = f"💕 {YOUR_NAME} caught your tiny smile: 'AHA! You're not even really mad at me!' 😜"
                st.rerun()

        if st.session_state.jungle_argued:
            if st.button("🌑 Wait... the sun is setting! Continue →", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 3
                st.session_state.jungle_hp = 60
                st.session_state.jungle_log = "🌙 Dusk falls over the jungle! Spooky owl noises echo nearby... time to team up!"
                st.rerun()

    # STAGE 3: CO-OP SURVIVAL MINI-GAME
    elif stage == 3:
        if st.session_state.jungle_log:
            st.warning(st.session_state.jungle_log)

        done_count = len(st.session_state.jungle_survived_tasks)
        st.markdown(
            f"""
            <div class="story-card">
                <b>🏕️ LEVEL 3: Survive the Jungle Together! ({done_count}/2 Tasks Done)</b><br><br>
                Arguing won't keep you safe in the dark! Suddenly {YOUR_NAME} grabs your hand: <i>"Okay, truce! Team Hala & Rahul back in action!"</i><br>
                Complete <b>any 2 survival moves</b> together to survive the night:
            </div>
            """,
            unsafe_allow_html=True,
        )

        s1, s2, s3 = st.columns(3)
        with s1:
            done_fire = "fire" in st.session_state.jungle_survived_tasks
            if st.button("🔥 Campfire ✅" if done_fire else "🔥 Build Campfire", disabled=done_fire, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("fire")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = f"🔥 Crackling fire lit! {YOUR_NAME} cheered like he just invented electricity!"
                st.rerun()
        with s2:
            done_snack = "snack" in st.session_state.jungle_survived_tasks
            if st.button("🍌 Snacks ✅" if done_snack else "🍌 Share Snacks", disabled=done_snack, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("snack")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = f"🍌 {YOUR_NAME} gave you the bigger half of the last jungle snack. True love!"
                st.rerun()
        with s3:
            done_leaf = "leaf" in st.session_state.jungle_survived_tasks
            if st.button("🌿 Shelter ✅" if done_leaf else "🌿 Cozy Shelter", disabled=done_leaf, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("leaf")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = f"🌿 Cozy leaf hut built! Surprisingly waterproof and super snuggly!"
                st.rerun()

        if len(st.session_state.jungle_survived_tasks) >= 2:
            if st.button("✨ Night Survived! Sit by the Campfire →", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 4
                st.session_state.jungle_hp = 100
                st.session_state.jungle_log = ""
                st.rerun()

    # STAGE 4: CAMPFIRE PEACE & FALLING IN LOVE
    elif stage == 4:
        st.markdown(
            f"""
            <div class="story-card">
                <b>🔥 LEVEL 4: Warm Fire, Quiet Stars & One Confession</b><br><br>
                Safe, warm, and well-fed, you both sit side-by-side watching sparks float up toward the stars.<br><br>
                {YOUR_NAME} looks over at you softly and whispers:<br>
                <i>"Okay fine... maybe I WAS holding the map upside down. You were right the whole time, {GIRLFRIEND_NAME}. "
                "Thank you for saving us—and honestly? Even getting totally lost in a jungle feels like magic as long as it's with you."</i> ❤️
            </div>
            """,
            unsafe_allow_html=True,
        )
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

    # STAGE 5: VICTORY SCREEN
    elif stage == 5:
        st.markdown(
            f"""
            <div class="hug-msg-box" style="border-left-color:#00f5d4;">
                <h3 style="margin-top:0;">🏆 ARCADE GAME CLEARED: LOVE WINS! 🏆</h3>
                Even when we argue over silly directions, even when the jungle gets dark—we always figure it out together, survive anything, and end up loving each other even more.<br><br>
                <b>Final Score:</b> {GIRLFRIEND_NAME} + {YOUR_NAME} = <b>Infinite Love & Zero Regrets!</b> ❤️🌴
            </div>
            """,
            unsafe_allow_html=True,
        )
        v1, v2 = st.columns(2)
        with v1:
            if st.button("🔄 Play Arcade Again", use_container_width=True):
                reset_jungle_game()
                st.rerun()
        with v2:
            if st.button(f"🏆 Tell {YOUR_NAME} I Beat the Game!", use_container_width=True, type="primary"):
                st.balloons()
                st.success(f"WINNER WINNER! Screenshot this victory screen and send it to {YOUR_NAME} to claim your real-life victory hug! 🤗💗")


# ==============================================================================
# HUG DATA DEFINITIONS
# ==============================================================================
HUGS = {
    "miss_you": {
        "title": "🥺 I Miss You Hug",
        "subtitle": f"When {YOUR_NAME} is missing {GIRLFRIEND_NAME} terribly",
        "message": f'"Close your eyes, {GIRLFRIEND_NAME}. Imagine I\'m holding you really tight right now. I miss you, sweetheart."',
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
    st.header("🧸 Teddy Dress-Up")
    st.session_state.teddy_outfit = st.radio(
        f"Dress {YOUR_NAME}'s Teddy:",
        ["Rahul's Hoodie", "Cozy Pajamas", "Classic Teddy"],
    )
    st.divider()
    st.metric("💗 Total Hugs Claimed", st.session_state.total_hugs)
    st.metric("✨ Unique Hugs Explored", f"{len(st.session_state.unlocked_hugs)} / 7")
    st.metric("📖 Scenarios Completed", f"{len(st.session_state.completed_stories)} / {len(SCENARIOS)}")


# ==============================================================================
# TOP HEADER + TIME-AWARE GREETING
# ==============================================================================
hour = get_ist_hour()
if 5 <= hour < 12:
    time_msg = f"Good morning, sunshine {GIRLFRIEND_NAME}! ☀️"
elif 12 <= hour < 17:
    time_msg = f"Happy afternoon, {GIRLFRIEND_NAME}! Hope you're smiling 💕"
elif 17 <= hour < 22:
    time_msg = f"Good evening, {GIRLFRIEND_NAME}! Time to unwind 🌆"
else:
    time_msg = f"Late night thoughts, {GIRLFRIEND_NAME}? Don't forget your Goodnight Hug 🌙"

st.markdown(
    f"""
    <div class="hero-box">
        <h1 style="margin-bottom:4px;">💗 {GIRLFRIEND_NAME}'s Hug Collection</h1>
        <p style="margin:0; font-weight:600;">{time_msg}</p>
        <div style="margin-top:10px;">
            <span class="badge-pill">🤗 Hugs Claimed: {st.session_state.total_hugs}</span>
            <span class="badge-pill">🧸 Explored: {len(st.session_state.unlocked_hugs)}/7</span>
            <span class="badge-pill">📖 Scenarios: {len(st.session_state.completed_stories)}/{len(SCENARIOS)}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# MAIN NAVIGATION BAR (4 BUTTONS INCLUDING STORIES & SURPRISES)
# ==============================================================================
nav1, nav2, nav3, nav4 = st.columns(4)
with nav1:
    if st.button("HUGS 🤗", use_container_width=True, type="primary" if st.session_state.active_view == "menu" else "secondary"):
        st.session_state.active_view = "menu"
        st.session_state.selected_hug = None
        st.session_state.selected_scenario = None
        st.rerun()
with nav2:
    if st.button("📖 Stories & Surprises", use_container_width=True, type="primary" if st.session_state.active_view == "stories" else "secondary"):
        st.session_state.active_view = "stories"
        st.session_state.selected_scenario = None
        st.rerun()
with nav3:
    if st.button("🔒 Secret VIP Hug", use_container_width=True, type="primary" if st.session_state.active_view == "quiz" else "secondary"):
        st.session_state.active_view = "quiz"
        st.rerun()
with nav4:
    if st.button("🎟️ Hug Vouchers", use_container_width=True, type="primary" if st.session_state.active_view == "vouchers" else "secondary"):
        st.session_state.active_view = "vouchers"
        st.rerun()


# ==============================================================================
# VIEW 1: HUG COLLECTION MENU
# ==============================================================================
if st.session_state.active_view == "menu":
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
                        <div style="background:{card_bg}; border:2px solid {card_border}; border-radius:18px; padding:14px; margin-bottom:8px; min-height:95px;">
                            <div style="font-weight:700; font-size:1.05rem;">{info['title']}{explored}</div>
                            <div style="font-size:0.86rem; opacity:0.85; margin-top:4px;">{info['subtitle']}</div>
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
                <div style="background:{card_bg}; border:2px solid {card_border}; border-radius:18px; padding:16px; margin-bottom:10px;">
                    <div style="font-weight:700; font-size:1.1rem;">{s_info['title']}{done_badge}</div>
                    <div style="font-size:0.9rem; opacity:0.88; margin-top:4px;">{s_info['subtitle']}</div>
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

        st.markdown(
            f"""
            <div style="background:{card_bg}; border:2px dashed {card_border}; border-radius:18px; padding:14px; margin-top:14px; text-align:center; opacity:0.78;">
                ✨ <b>More Scenarios & Surprises Coming Soon...</b><br>
                <span style="font-size:0.85rem;">{YOUR_NAME} is always thinking of new ways to make you smile 💕</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    else:
        s_key = st.session_state.selected_scenario
        scenario = SCENARIOS[s_key]

        # Route to Arcade Mode if scenario type is arcade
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

            st.markdown(
                f'<div class="story-card">{pages[step]}</div>',
                unsafe_allow_html=True,
            )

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
                    render_story_surprise_animation(night_mode=scenario.get("night_vibe", True))
                    st.markdown(
                        f"""
                        <div class="hug-msg-box" style="border-left-color:#c77dff;">
                            <h4 style="margin-top:0;">{scenario['surprise_title']}</h4>
                            {scenario['surprise_message']}
                        </div>
                        """,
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
                        st.markdown(
                            f'<div class="reason-pill">{st.session_state.bonus_smile_note}</div>',
                            unsafe_allow_html=True,
                        )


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
                st.error("Hmm, close! Check your answers (hint: check the nickname!) 💕")
    else:
        st.subheader("👑 Secret VIP Hug Unlocked!")
        render_hug_animation("secret_vip")
        st.markdown(
            f"""
            <div class="hug-msg-box">
            "No matter how many miles, busy days, or sleepless nights come between us—my arms will always belong to you, {GIRLFRIEND_NAME}. You are my favorite chapter." ❤️
            </div>
            """,
            unsafe_allow_html=True,
        )


# ==============================================================================
# VIEW 5: HUG BANK & REAL-LIFE VOUCHERS
# ==============================================================================
elif st.session_state.active_view == "vouchers":
    if st.button("← Back to All Hugs"):
        st.session_state.active_view = "menu"
        st.rerun()

    st.subheader("🎟️ Hala's Real-Life Hug Vouchers")
    explored_count = len(st.session_state.unlocked_hugs)

    if explored_count < 3:
        st.warning(
            f"Explore at least **3 different hugs** in the collection to unlock your real-life vouchers! ({explored_count}/3 unlocked)"
        )
    else:
        st.success(f"Yay! You unlocked real-life vouchers! Screenshot any claimed voucher and send it to {YOUR_NAME} to redeem! 💕")
        vouchers = [
            "🎟️ 10-Minute Non-Stop Tight Cuddle",
            "🎟️ Free Ice Cream / Boba Date",
            "🎟️ 5 Forehead Kisses on Demand",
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
        f"""
        <div class="hug-msg-box" style="border-left-color:#c77dff;">
            {SECRET_LOVE_LETTER}
        </div>
        """,
        unsafe_allow_html=True,
    )
elif st.session_state.easter_egg_clicks > 0:
    st.caption(f"✨ Keep tapping... ({st.session_state.easter_egg_clicks}/3)")