from pathlib import Path
import re
import streamlit as st

st.set_page_config(
    page_title="Order Management Software: A Practical Business Guide",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

TARGET_URL = "https://www.easyvend.com.au/online-order-management-system/"
BASE_DIR = Path(__file__).parent

st.markdown("""
<style>
    :root { color-scheme: light; }
    .stApp { background: #fff; color: #202b38; }
    .block-container { max-width: 980px; padding-top: 2rem; padding-bottom: 3rem; }
    .hero-kicker { text-transform: uppercase; letter-spacing: .12em; font-size: .72rem;
        font-weight: 700; color: #58748d; margin-bottom: .5rem; }
    .hero-deck { font-size: 1.08rem; color: #5b6876; line-height: 1.7; max-width: 780px; }
    .hero-panel { background: #f5f8fb; border: 1px solid #e7edf2;
        border-radius: 14px; padding: 1.15rem 1.3rem; margin: 1.25rem 0 1.5rem;
        color: #344456; line-height: 1.7; }
    [data-testid="stSidebar"] { background: #f7f9fb; border-right: 1px solid #e9eef3; }
    [data-testid="stSidebar"] a { color: #315d78; text-decoration: none; }
    .stMarkdown h2 { padding-top: 1.1rem; border-bottom: 1px solid #edf0f3; padding-bottom: .4rem; }
    .stMarkdown h3 { padding-top: .35rem; }
    a { text-underline-offset: 3px; }
    div[data-testid="stImage"] img { border-radius: 12px; }
    footer { visibility: hidden; height: 0; }
    #MainMenu { visibility: hidden; }
    @media (max-width: 700px) {
      .block-container { padding-left: 1rem; padding-right: 1rem; padding-top: 1.3rem; }
      .hero-panel { padding: 1rem; }
    }
</style>
""", unsafe_allow_html=True)

article_path = BASE_DIR / "article.md"
image_path = BASE_DIR / "order-management-illustration.png"
if not article_path.exists():
    st.error("The article.md file is missing. Add it beside app.py in the repository.")
    st.stop()

article = article_path.read_text(encoding="utf-8")
headings = re.findall(r"^(#{2,3})\s+(.+)$", article, flags=re.MULTILINE)

with st.sidebar:
    st.markdown("## Article contents")
    st.caption("Jump to a section")
    for level, heading in headings:
        anchor = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
        label = f"　{heading}" if len(level) == 3 else heading
        st.markdown(f"[{label}](#{anchor})")

st.markdown('<div class="hero-kicker">Practical business guide</div>', unsafe_allow_html=True)
st.title("How to Choose the Right Order Management Software for Your Business")
st.markdown(
    '<p class="hero-deck">A straightforward guide to organising customer orders, reducing manual administration and connecting fulfilment workflows as your business grows.</p>',
    unsafe_allow_html=True,
)

if image_path.exists():
    st.image(str(image_path), use_container_width=True)

st.markdown(
    '<div class="hero-panel">Order management software helps bring order capture, processing, inventory coordination and fulfilment into one organised workflow. This guide covers the main features to assess and the questions to ask before choosing a system.</div>',
    unsafe_allow_html=True,
)
st.markdown(article, unsafe_allow_html=False)
