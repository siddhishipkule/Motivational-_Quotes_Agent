import streamlit as st
from crew_agent import MotivationalCrew   

st.set_page_config(page_title="Motivational Quote Generator", page_icon="✨", layout="wide")

# ---- BEAUTIFUL BACKGROUND + SIDE EMOJIS ----
st.markdown("""
<style>

body {
    margin: 0;
    padding: 0;
    background: linear-gradient(120deg, #ff9a9e 0%, #fad0c4 20%, #fbc2eb 40%, #a18cd1 60%, #fad0c4 80%, #ffecd2 100%);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
}

@keyframes gradientBG {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.main-block {
    background: rgba(255, 255, 255, 0.60);
    backdrop-filter: blur(8px);
    padding: 35px;
    border-radius: 18px;
    max-width: 650px;
    margin: auto;
    box-shadow: 0px 4px 25px rgba(0,0,0,0.2);
}

.left-emojis {
    position: fixed;
    left: 15px;
    top: 30%;
    font-size: 45px;
}

.right-emojis {
    position: fixed;
    right: 15px;
    top: 30%;
    font-size: 45px;
}

@media (max-width: 768px) {
    .left-emojis, .right-emojis {
        font-size: 30px;
        top: 20%;
    }
}

h1, h3, label {
    color: #ff6f00 !important;
}

</style>

<div class="left-emojis">💡🔥🚀✨</div>
<div class="right-emojis">🌈💬🎯🌟</div>

""", unsafe_allow_html=True)

# ---------------- UI START -------------------
st.markdown("<div class='main-block'>", unsafe_allow_html=True)

st.markdown(
    "<h1 style='text-align:center;'>✨ Motivational Quote Generator 💬</h1>",
    unsafe_allow_html=True
)

category = st.selectbox(
    "🌈 Select Category",
   ["Success", "Life", "Happiness", "Focus", "Discipline", "Courage", "Motivation","leadership"]
)

tone = st.selectbox(
    "🎭 Select Tone",
    ["Inspirational", "Funny", "Serious", "Emotional", "Powerful","energetic", "calm", "philosophical"]
)

length = st.selectbox(
    "📏 Quote Length",
    ["Short", "Medium", "Long"]
)

# ---- BUTTON STYLE ----
st.markdown("""
<style>
div.stButton > button:first-child {
    background-color: #ff6f00;
    color: white;
    border-radius: 10px;
    padding: 10px 22px;
    font-size: 18px;
}
div.stButton > button:first-child:hover {
    background-color: #ff8f00;
}
</style>
""", unsafe_allow_html=True)

# ---------------- FUNCTIONALITY -------------------
if st.button("✨ Generate Quote"):
    crew = MotivationalCrew()
    quote = crew.generate(category, tone, length)

    st.success(f"🌟 **Your Quote:**\n\n\"{quote}\"")

    # Store quote temporarily in session
    st.session_state["last_quote"] = quote

# ---- EXPLAIN QUOTE BUTTON ----
if "last_quote" in st.session_state:
    if st.button("🔍 Explain This Quote"):
        crew = MotivationalCrew()
        explanation = crew.explain(st.session_state["last_quote"])
        st.info(f"🧠 **Explanation:**\n\n{explanation}")

st.markdown("</div>", unsafe_allow_html=True)
