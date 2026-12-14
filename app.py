from pathlib import Path
import re
import streamlit as st

st.set_page_config(
    page_title="How to Choose the Right Order Management Software",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

TARGET_URL = "https://www.easyvend.com.au/online-order-management-system/"
IMAGE_URL = "https://easyvend.com.au/wp-content/uploads/2025/03/EasyVend-Supplier-Solution-img.png"

st.markdown("""
<style>
    .block-container {max-width: 1050px; padding-top: 2.2rem; padding-bottom: 4rem;}
    .article-kicker {text-transform: uppercase; letter-spacing: .13em; font-size: .76rem;
                     font-weight: 700; color: #3b82a0; margin-bottom: .5rem;}
    .article-deck {font-size: 1.15rem; color: #5b6775; line-height: 1.65;}
    .article-image-caption {font-size: .82rem; color: #778391; margin-top: -.5rem;}
    [data-testid="stSidebar"] {background: #f4f7fa;}
    .stMarkdown h2 {padding-top: .8rem; border-bottom: 1px solid #e8edf2; padding-bottom: .35rem;}
    a {text-underline-offset: 3px;}
    @media (max-width: 700px) {
      .block-container {padding-left: 1rem; padding-right: 1rem;}
    }
</style>
""", unsafe_allow_html=True)

article_path = Path(__file__).parent / "article.md"
if not article_path.exists():
    st.error("The article.md file is missing. Add it beside app.py in the repository.")
    st.stop()

article = article_path.read_text(encoding="utf-8")

# Build a compact contents menu from H2/H3 headings.
headings = re.findall(r"^(#{2,3})\s+(.+)$", article, flags=re.MULTILINE)
with st.sidebar:
    st.markdown("## In this guide")
    st.caption("Jump to a topic")
    for level, heading in headings:
        anchor = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
        label = f"　{heading}" if len(level) == 3 else heading
        st.markdown(f"[{label}](#{anchor})")
    st.divider()
    st.markdown("### Related resource")
    st.link_button("Explore EasyVend order management", TARGET_URL, use_container_width=True)

st.markdown('<div class="article-kicker">Order management guide</div>', unsafe_allow_html=True)
st.title("How to Choose the Right Order Management Software for Your Business")
st.markdown(
    '<p class="article-deck">A practical guide to organising customer orders, reducing manual administration and connecting fulfilment workflows as your business grows.</p>',
    unsafe_allow_html=True,
)

try:
    st.image(
        IMAGE_URL,
        caption="EasyVend supplier dashboard image. Confirm reuse permission before publishing.",
        use_container_width=True,
    )
except Exception:
    st.info("The article image could not be loaded. The article remains available below.")

st.markdown("---")
st.markdown(article, unsafe_allow_html=False)

st.divider()
st.markdown("### Explore order management solutions")
st.write(
    "See how an online order management system may support customer ordering and business workflows."
)
st.link_button("Visit EasyVend's online order management system", TARGET_URL)
st.caption(
    "Independent informational article. Confirm current product features, integrations, pricing, "
    "and availability directly with the provider."
)
