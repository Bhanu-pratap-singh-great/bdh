import streamlit as st

st.set_page_config(page_title="CSS Test 2", layout="wide")

# Test 1: st.markdown for style tag
st.markdown("""
<style>
body, .stApp {
    background-color: #1a1a2e !important;
    color: white !important;
}
.test-styled-div {
    background: #FF0000;
    color: white;
    padding: 20px;
    border-radius: 10px;
    font-size: 20px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="test-styled-div">Test - does the style from st.markdown apply?</div>', unsafe_allow_html=True)
st.write("Is the background DARK? If yes, st.markdown works for <style>.")

# Test 2: Separate style and link
st.markdown("""
<style>
.another-test { background: #00AA00; color: white; padding: 20px; border-radius: 10px; text-align: center; font-size: 20px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="another-test">Test 2 - separate style block</div>', unsafe_allow_html=True)

# Test 3: Very large CSS block (500+ lines equivalent)
big_css = """
<style>
.big-test { background: #0000FF; color: white; padding: 20px; border-radius: 10px; text-align: center; font-size: 20px; }
""" + "\n".join([f".dummy-class-{i} {{ color: #{'%06x' % (i*1234 % 0xFFFFFF)}; }}" for i in range(500)]) + """
</style>
"""
st.markdown(big_css, unsafe_allow_html=True)
st.markdown('<div class="big-test">Test 3 - very large CSS block (500+ rules)</div>', unsafe_allow_html=True)

# Test 4: CSS with <link> tag
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
.font-test { font-family: 'JetBrains Mono', monospace; background: #FF6600; color: white; padding: 20px; border-radius: 10px; text-align: center; font-size: 20px; }
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="font-test">Test 4 - CSS with link tag (JetBrains Mono)</div>', unsafe_allow_html=True)
