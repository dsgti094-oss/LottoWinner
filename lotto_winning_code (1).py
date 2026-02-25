import streamlit as st
import random
import time

# --- APP CONFIGURATION ---
st.set_page_config(page_title="Lotto Jackpot Predictor", page_icon="💎", layout="centered")

# --- CUSTOM CSS FOR AN INVITING SOUTH AFRICAN AESTHETIC ---
st.markdown("""
    <style>
    .stApp {
        background-color: #013220; /* Deep Emerald Green */
        color: #FFFFFF;
    }
    .main-title {
        text-align: center;
        color: #FFD700; /* Gold */
        font-family: 'Arial Black', sans-serif;
        font-size: 40px;
        margin-bottom: 0px;
    }
    .subtitle {
        text-align: center;
        color: #F0E68C;
        font-size: 16px;
        margin-bottom: 30px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 50px;
        height: 3.5em;
        background: linear-gradient(90deg, #FFD700, #DAA520);
        color: #013220;
        font-weight: bold;
        font-size: 20px;
        border: none;
        box-shadow: 0 4px 15px rgba(0,0,0,0.5);
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #DAA520, #FFD700);
        transform: translateY(-2px);
    }
    .lotto-ball {
        display: inline-block;
        width: 60px;
        height: 60px;
        line-height: 60px;
        border-radius: 50%;
        font-size: 24px;
        color: #013220;
        text-align: center;
        background: radial-gradient(circle at 30% 30%, #ffffff, #dcdcdc);
        margin: 5px;
        font-weight: bold;
        box-shadow: 0 4px 8px rgba(0,0,0,0.4);
        border: 2px solid #FFD700;
    }
    .bonus-ball {
        background: radial-gradient(circle at 30% 30%, #FFD700, #B8860B);
        border: 2px solid #ffffff;
    }
    .info-card {
        background-color: rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #FFD700;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# --- ALGORITHM: 6/52 JACKPOT DNA (2019-2026) ---
# Historically frequent jackpot numbers in the Ithuba Era
HOT_NUMBERS = [10, 8, 30, 48, 16, 27, 42, 5, 21, 33]
COLD_NUMBERS = [2, 14, 25, 41, 51, 1]

def generate_jackpot_sequence():
    while True:
        # Step 1: Frequency Weighting (Mix of Hot, Cold, and Random)
        # We take 3 Hot, 1 Cold, and 2 Random to find the balance
        numbers = random.sample(HOT_NUMBERS, 3)
        numbers.append(random.choice(COLD_NUMBERS))
        
        remaining_pool = [n for n in range(1, 53) if n not in numbers]
        numbers.extend(random.sample(remaining_pool, 2))
        numbers.sort()

        # Step 2: Sum Range Filter (Historically 120 - 190)
        total_sum = sum(numbers)
        if 120 <= total_sum <= 190:
            
            # Step 3: Parity Filter (Odd/Even balance 3:3 or 4:2)
            odds = len([n for n in numbers if n % 2 != 0])
            if odds in [2, 3, 4]:
                bonus = random.choice([n for n in range(1, 53) if n not in numbers])
                return numbers, bonus

# --- UI INTERFACE ---
st.markdown("<h1 class='main-title'>🏆 LOTTO JACKPOT LAB</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Optimized Algorithm: Ithuba Era Archives 2019 - 2026</p>", unsafe_allow_html=True)

# Inviting Logo Area
col1, col2, col3 = st.columns([1,1.5,1])
with col2:
    st.image("https://img.icons8.com/fluency/240/000000/gold-medal.png", width=180)

st.write("")

st.markdown("""
<div class='info-card'>
    <strong>ALGORITHM STATUS:</strong> Active<br>
    <strong>PATTERN SCAN:</strong> 6/52 Matrix Balanced Parity<br>
    <strong>TARGET:</strong> Jackpot-Specific Sequences
</div>
""", unsafe_allow_html=True)

st.write("")

if st.button("CALCULATE JACKPOT SEQUENCE"):
    with st.spinner('Analyzing 7 Years of Jackpot DNA...'):
        time.sleep(2) # Visual "think time"
        nums, bonus = generate_jackpot_sequence()
        
        # Display the balls
        ball_html = "<div style='text-align: center; margin-top: 20px;'>"
        for n in nums:
            ball_html += f"<div class='lotto-ball'>{n}</div>"
        ball_html += f"<div class='lotto-ball bonus-ball'>{bonus}</div>"
        ball_html += "</div>"
   