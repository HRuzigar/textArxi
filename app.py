import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Sınaq İmtahanı", layout="centered")

@st.cache_data
def load_data():
    df = pd.read_excel("suallar.xlsx")
    data = df.fillna("").to_dict('records')
    
    prepared_questions = []
    for q in data:
        correct_text = str(q['A']).strip()
        all_options = [str(q['A']), str(q['B']), str(q['C']), str(q['D']), str(q['E'])]
        all_options = [opt for opt in all_options if opt.strip() != ""]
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

# Səhifə idarəetməsi
if 'current_page' not in st.session_state:
    st.session_state.current_page = 0

QUESTIONS_PER_PAGE = 50
start_idx = st.session_state.current_page * QUESTIONS_PER_PAGE
end_idx = start_idx + QUESTIONS_PER_PAGE
current_questions = st.session_state.all_questions[start_idx:end_idx]

st.title("💻 Kompüterin arxitekturası")
st.write(f"Suallar: {start_idx + 1} - {min(end_idx, len(st.session_state.all_questions))}")
st.write("---")

# Sualların inşası
for i, q in enumerate(current_questions):
    st.markdown(f"**{start_idx + i + 1}.** {q['sual_metni']}")
    
    choice = st.radio(
        "Variant seçin:",
        q['qarisiq_variantlar'],
        key=f"q_{start_idx + i}",
        index=None,
        label_visibility="collapsed" # Vizual təmizlik üçün etiketi gizlədirik
    )
    
    if choice:
        if choice.strip() == q['dogru_cavab']:
            st.success("✅ Doğrudur")
        else:
            st.error(f"❌ Yanlış. Düzgün cavab: {q['dogru_cavab']}")
    st.write("")

st.write("---")

# Keçid düymələri
col1, col2 = st.columns(2)

with col1:
    if st.session_state.current_page > 0:
        if st.button("⬅️ Əvvəlki 50"):
            st.session_state.current_page -= 1
            st.rerun()

with col2:
    if end_idx < len(st.session_state.all_questions):
        if st.button("Növbəti 50 ➡️"):
            st.session_state.current_page += 1
            st.rerun()