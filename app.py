import streamlit as st
import pandas as pd
import random

# Səhifə tənzimləmələri
st.set_page_config(page_title="Sınaq İmtahanı", layout="centered")

# Ağ fon və qara mətn üçün dizayn (CSS)
st.markdown("""
    <style>
    .stApp { background-color: white; }
    h1, h2, h3, p, span, div, label, .stMarkdown { color: black !important; }
    .stRadio label { color: black !important; font-weight: 500; }
    .stButton>button { color: white !important; background-color: #007bff; border: none; }
    hr { border-top: 1px solid #eee !important; }
    </style>
    """, unsafe_allow_html=True)

@st.cache_data
def load_data():
    # Excel faylını oxuyuruq
    df = pd.read_excel("suallar.xlsx")
    data = df.fillna("").to_dict('records')
    
    prepared_questions = []
    for q in data:
        # Excel-də 'A' sütunu doğru cavab kimi qəbul edilir [cite: 1]
        correct_text = str(q['A']).strip()
        all_options = [str(q['A']), str(q['B']), str(q['C']), str(q['D']), str(q['E'])]
        # Boş variantları təmizləyirik [cite: 1]
        all_options = [opt for opt in all_options if opt.strip() != ""]
        # Variantları təsadüfi qarışdırırıq [cite: 1]
        random.shuffle(all_options)
        
        prepared_questions.append({
            'sual_metni': q['Sual'],
            'qarisiq_variantlar': all_options,
            'dogru_cavab': correct_text
        })
    return prepared_questions

# Sualları yükləyirik
if 'all_questions' not in st.session_state:
    st.session_state.all_questions = load_data()

# Səhifə idarəetməsi (100 suallıq bölmələr üçün) 
if 'current_page' not in st.session_state:
    st.session_state.current_page = 0

QUESTIONS_PER_PAGE = 100
start_idx = st.session_state.current_page * QUESTIONS_PER_PAGE
end_idx = start_idx + QUESTIONS_PER_PAGE
current_questions = st.session_state.all_questions[start_idx:end_idx]

st.title("💻 Obyektlərin modelləşdirilməsi")
st.write(f"Suallar: **{start_idx + 1} - {min(end_idx, len(st.session_state.all_questions))}**")
st.write("---")

# Sualların inşası 
for i, q in enumerate(current_questions):
    # Excel-də nömrələmə olduğu üçün kodla əlavə nömrə artırmırıq 
    st.markdown(f"**{q['sual_metni']}**")
    
    choice = st.radio(
        "Variant seçin:",
        q['qarisiq_variantlar'],
        key=f"q_{start_idx + i}",
        index=None,
        label_visibility="collapsed"
    )
    
    if choice:
        if choice.strip() == q['dogru_cavab']:
            st.success("✅ Doğrudur") # Xəta verən hissə təmizləndi [cite: 4]
        else:
            # Xəta verən 'cite' ifadələri tamamilə silindi [cite: 5]
            st.error(f"❌ Yanlış. Düzgün cavab: {q['dogru_cavab']}")
    st.write("")

st.write("---")

# Keçid düymələri [cite: 5]
col1, col2 = st.columns(2)

with col1:
    if st.session_state.current_page > 0:
        if st.button("⬅️ Əvvəlki 100"):
            st.session_state.current_page -= 1
            st.rerun()

with col2:
    if end_idx < len(st.session_state.all_questions):
        if st.button("Növbəti 100 ➡️"):
            st.session_state.current_page += 1
            st.rerun() # [cite: 6]