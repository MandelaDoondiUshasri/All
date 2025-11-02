import streamlit as st
from datetime import date

st.set_page_config(page_title="HAPPY ANNIVERSARY💫", page_icon="💖", layout="wide")

# ---------- CSS for Styling ----------
st.markdown("""
<style>
body {
    font-family: 'Poppins', sans-serif;
}
h1, h2, h3 {
    text-align: center;
}
div.block-container {
    padding-top: 2rem;
}
.month-card {
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 0px 25px rgba(255, 192, 203, 0.3);
    margin-top: 25px;
    text-align: center;
    color: #222;
    font-size: 18px;
    line-height: 1.6;
}
.footer {
    text-align: center;
    color: #ff99cc;
    font-style: italic;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.markdown("<h1 style='color:#ff66a3;'>💫 Our 12-Month Journey 💫</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='color:#ffb3cc;'>From November 3, 2024 — a story of smiles, growth, and memories 🌷</h3>", unsafe_allow_html=True)

start_date = date(2024, 11, 3)
days_passed = (date.today() - start_date).days
st.write(f"🗓️ **{days_passed} days** of realtionship 💞")

# ---------- Month Options ----------
months = [
    "Month 1 - November: The Beginning 🌸",
    "Month 2 - December: The Comfort ❄️",
    "Month 3 - January: New Vibes 🎆",
    "Month 4 - February: Warm Bonds 💌",
    "Month 5 - March: Few heart breaks🌼",
    "Month 6 - April: Unspoken Care 🌈",
    "Month 7 - May: Endless Talks ☀️",
    "Month 8 - June: Unbreakable Trust 🌻",
    "Month 9 - July: Little Fights, Big Love 💫",
    "Month 10 - August: Shared Dreams 🌙",
    "Month 11 - September: Forever Moments 🦋",
    "Month 12 - October: A Year of Us 💖"
]

choice = st.selectbox("✨ Choose a Month to Relive the Memory ✨", months)

# ---------- Background Color per Month ----------
bg_colors = {
    months[0]: "linear-gradient(135deg, #ffe6f2, #fff0fa)",   # Soft pink
    months[1]: "linear-gradient(135deg, #e6f7ff, #f0f8ff)",   # Light blue
    months[2]: "linear-gradient(135deg, #fff3e6, #fff0cc)",   # Peach
    months[3]: "linear-gradient(135deg, #ffe6ff, #f9ccff)",   # Lavender
    months[4]: "linear-gradient(135deg, #f2ffe6, #eaffcc)",   # Mint green
    months[5]: "linear-gradient(135deg, #e6faff, #ccf5ff)",   # Sky blue
    months[6]: "linear-gradient(135deg, #fff0e6, #ffd9b3)",   # Warm orange
    months[7]: "linear-gradient(135deg, #fff5e6, #ffe0b3)",   # Golden hue
    months[8]: "linear-gradient(135deg, #e6e6ff, #ccccff)",   # Light purple
    months[9]: "linear-gradient(135deg, #e6f9ff, #b3ecff)",   # Aqua
    months[10]: "linear-gradient(135deg, #f9e6ff, #f0ccff)",  # Violet pink
    months[11]: "linear-gradient(135deg, #ffe6f2, #ffd6eb)"   # Romantic pink
}

# ---------- Messages ----------
messages = {
    months[0]: "**November — The Beginning 🌸**\n\nIt all started with a msg asking nannu pelli chesukuntava and endless smiles. November marked the start of something genuine and warm. I LOVEE YOUU 💬💞",
    months[1]: "**December — The Comfort ❄️**\n\nCozy talks, late nyt chats ,laughter, and care — December felt like a soft blanket of relationship. I LOVEEEE YOUUUUUU ☕💫",
    months[2]: "**January — New Vibes 🎆**\n\nA fresh year, a stronger bond. We carried light into each other’s worlds It all felt very happy and I can finally say that nenu na laaga undachu ni deggera and you will always accept the way iam. I LOVEEEEE YOUUU🎇",
    months[3]: "**February — Warm Bonds 💌**\n\nIt wasn’t about gifts, but understanding — a silent warmth that stayed Everything was so happy like may be nene the most happiest person in the world nitho unte . I LOVEEE YOUUU💗",
    months[4]: "**March — Few Heart break 🌼**\n\nEvery chat turned into a memory. Kuni chala chedhu vishayalu Laughter got vanished because of vanish .Adhi literally chala badha esindhi nen okate fix ayya aroju niku em ayna aythe nen chanipodham ani anthe but again we know manam elanti goadava ayna sare oka I LOVEE YOUU tho end cheseskuntam ... I LOVEE YOUUU 🎶",
    months[5]: "**April — Unspoken Care 🌈**\n\nSometimes, words weren’t needed — the care said it all. Again i felt as the most happy and lucky person in the world .I LOVEEE YOUUU 🌷",
    months[6]: "**May — Endless Talks ☀️**\n\nLong conversations, shared dreams — time felt slower, yet sweeter.Naku ni gurinchi chepamante enni ayna chepachu bcoz you are the most beautiful and gentle man in this whole world nenu ninnu ista padinantha evarni padalehdu padanu kuda . I LOVEEEE YOUUU 💫",
    months[7]: "**June — Unbreakable Trust 🌻**\n\nNo promises, just trust — and that was enough. Naku nilo unde aa genunity ala chepali ante chala qualties asalu nuv evarki comparion ee kadhu YOU ARE THE BEST anthe it is a single sentence. I LOVEEE YOUUU 🌿",
    months[8]: "**July — Little Fights, Big Love 💫**\n\nEven the disagreements made us closer — because we always found our way back.Enni godavalu ochina at last undedhi manam and mana I LOVEEEEE YOUUUU 💞",
    months[9]: "**August — Shared Dreams 🌙**\n\nDreaming together made everything brighter.  Life got serious and we need to work hard for our marriage ani tensions unnai kani at the end of the day aaa tensions anni podaniki oka maata I LOVEEE YOUUU✨",
    months[10]: "**September — Forever Moments 🦋**\n\nLooking back, every moment was worth it. Enni godavalu ,enni memories , enni happy moments, kui sad moments ...BUt you know what kastam ayna nastam ayna nitho unte it is always happy . I LOVEEE YOUUUUU 🌸",
    months[11]: "**October — A Year of Us 💖**\n\nA full circle of friendship, care, and memories that never fade. Finally HAPPY ANNIVERSARY LOVE 💞 One year for those memeirs which never fade . One year for that relationship that is always an example for others . One year for those cute and sweet memories Actually Happy 2 and 1/2 anniversary .....I LOVEEEE YOUUU naku maatalu kuda ratle but seriously ,heartfully I loveeeeee youuuuu bangaram ....I LOVEEE YOUUU I LOVEEE YOUUUU YOU ArE THE BEST  NUvu oka diamond ra kanina tocher ni tatukunnav na pichi ni tatukunav nak eppudu deniki no chepav ......so at last i wanna say that I LOVEEE YOUUUU nannu pelli chesukuntava"
}

# ---------- Display ----------
bg = bg_colors[choice]
st.markdown(f"""
<div class='month-card' style='background: {bg};'>
    <h2>{choice}</h2>
    <p>{messages[choice]}</p>
</div>
""", unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown("<div class='footer'>🌸 Made with memories, smiles, love and care 🌸</div>", unsafe_allow_html=True)
