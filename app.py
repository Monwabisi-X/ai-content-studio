import streamlit as st
from utils.groq_utils import generate_text
from utils.image_utils import generate_image
from utils.prompt_optimizer import optimize_image_prompt
from PIL import Image, ImageDraw
import io
import math

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Content Studio",
    page_icon="✦",
    layout="wide",
)

# ── Generate logo in-memory (no external file needed) ─────────────────────────
def make_logo(size=80):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r = size // 5
    draw.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=(13, 13, 13, 255))
    cx, cy = size // 2, size // 2
    outer_r = int(size * 0.34)
    inner_r = int(size * 0.13)
    points = []
    for i in range(16):
        angle = math.radians(i * 180 / 8 - 90)
        rr = outer_r if i % 2 == 0 else inner_r
        points.append((cx + rr * math.cos(angle), cy + rr * math.sin(angle)))
    draw.polygon(points, fill=(124, 58, 237, 255))
    hole = int(size * 0.094)
    draw.ellipse([cx - hole, cy - hole, cx + hole, cy + hole], fill=(13, 13, 13, 255))
    return img

logo_img = make_logo(80)

# ── Global styles ──────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

    [data-testid="stSidebar"] {
        background: #0d0d0d;
        border-right: 1px solid #222;
    }
    [data-testid="stSidebar"] * { color: #e8e8e8 !important; }
    [data-testid="stSidebar"] .stSelectbox label {
        font-size: 0.72rem; letter-spacing: 0.12em;
        text-transform: uppercase; color: #666 !important; font-weight: 500;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background: #1a1a1a !important; border: 1px solid #333 !important; border-radius: 8px !important;
    }

    .main .block-container { padding-top: 1.5rem; max-width: 820px; }

    .wordmark-wrap { display: flex; flex-direction: column; justify-content: center; margin-left: 4px; }
    .wordmark-title { font-size: 1.45rem; font-weight: 600; letter-spacing: -0.02em; color: #0d0d0d; line-height: 1.1; }
    .wordmark-title span { color: #7c3aed; }
    .wordmark-sub { font-size: 0.75rem; color: #999; font-weight: 400; letter-spacing: 0.02em; margin-top: 1px; }
    .logo-divider { height: 1px; background: linear-gradient(to right, #e0e0e0 60%, transparent); margin: 0.6rem 0 1.4rem; }

    .tool-heading { font-size: 1.1rem; font-weight: 600; color: #0d0d0d; letter-spacing: -0.01em; margin-bottom: 1rem; }

    .stTextInput label, .stTextArea label, .stCheckbox label {
        font-size: 0.78rem !important; font-weight: 500 !important;
        letter-spacing: 0.06em !important; text-transform: uppercase !important; color: #666 !important;
    }
    .stTextInput input, .stTextArea textarea {
        font-family: 'DM Sans', sans-serif !important; font-size: 0.95rem !important;
        border: 1.5px solid #e0e0e0 !important; border-radius: 10px !important;
        background: #fafafa !important; transition: border-color 0.15s, box-shadow 0.15s !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #7c3aed !important;
        box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.1) !important; background: #fff !important;
    }

    .stFormSubmitButton > button {
        background: #0d0d0d !important; color: #fff !important; border: none !important;
        border-radius: 10px !important; font-family: 'DM Sans', sans-serif !important;
        font-size: 0.88rem !important; font-weight: 500 !important;
        letter-spacing: 0.03em !important; padding: 0.55rem 1.4rem !important;
        transition: background 0.15s, transform 0.1s !important;
    }
    .stFormSubmitButton > button:hover { background: #7c3aed !important; transform: translateY(-1px) !important; }

    .output-label { font-size: 0.7rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #7c3aed; margin-bottom: 0.4rem; }
    .output-card { background: #fafafa; border: 1px solid #e8e8e8; border-radius: 12px; padding: 1.4rem 1.6rem; margin-top: 0.8rem; line-height: 1.7; font-size: 0.95rem; color: #1a1a1a; }
    .hint-text { font-size: 0.74rem; color: #bbb; margin-top: -0.4rem; margin-bottom: 0.6rem; }
    .stCheckbox > label { font-size: 0.85rem !important; text-transform: none !important; letter-spacing: 0 !important; color: #444 !important; }

    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Header ─────────────────────────────────────────────────────────────────────
col_logo, col_words = st.columns([0.07, 0.93])
with col_logo:
    st.image(logo_img, width=52)
with col_words:
    st.markdown(
        '<div class="wordmark-wrap">'
        '<div class="wordmark-title">AI Content<span> Studio</span></div>'
        '<div class="wordmark-sub">Multimodal AI Productivity Platform</div>'
        '</div>',
        unsafe_allow_html=True,
    )

st.markdown('<div class="logo-divider"></div>', unsafe_allow_html=True)

# ── Sidebar ─────────────────────────────────────────────────────────────────────
with st.sidebar:
    sb1, sb2 = st.columns([0.22, 0.78])
    with sb1:
        st.image(logo_img, width=36)
    with sb2:
        st.markdown(
            "<div style='padding-top:4px;font-size:0.85rem;font-weight:600;"
            "letter-spacing:-0.01em;color:#e8e8e8'>AI Content Studio</div>",
            unsafe_allow_html=True,
        )
    st.markdown("<hr style='border-color:#222;margin:0.6rem 0'>", unsafe_allow_html=True)
    menu = st.selectbox(
        "Tool",
        ["✦  Image Generator", "✦  Blog Generator", "✦  Social Media Generator", "✦  Prompt Optimizer"],
    )
    menu = menu.replace("✦  ", "")
    st.markdown("<hr style='border-color:#222;margin:0.8rem 0'>", unsafe_allow_html=True)
    st.markdown(
        "<small style='color:#555;line-height:1.7'>"
        "Press <b style='color:#888'>Enter</b> in a text field to submit.<br>"
        "Press <b style='color:#888'>Ctrl+Enter</b> in a text area.</small>",
        unsafe_allow_html=True,
    )

# ── IMAGE GENERATOR ─────────────────────────────────────────────────────────────
if menu == "Image Generator":
    st.markdown('<div class="tool-heading">🖼  Image Generator</div>', unsafe_allow_html=True)
    with st.form("image_form"):
        prompt = st.text_area("DESCRIBE THE IMAGE YOU WANT",
            placeholder="A serene Japanese garden at dusk, photorealistic, golden hour lighting…", height=110)
        st.markdown('<div class="hint-text">Ctrl + Enter to generate</div>', unsafe_allow_html=True)
        optimize = st.checkbox("Optimize prompt automatically", value=True)
        submitted = st.form_submit_button("Generate Image →")
    if submitted and prompt.strip():
        final_prompt = prompt
        if optimize:
            with st.spinner("Optimising prompt…"):
                final_prompt = optimize_image_prompt(prompt)
        st.markdown('<div class="output-label">Final prompt</div>', unsafe_allow_html=True)
        st.code(final_prompt, language="")
        with st.spinner("Generating image…"):
            try:
                image_bytes = generate_image(final_prompt)
                image = Image.open(io.BytesIO(image_bytes))
                st.image(image, caption="Generated image", use_container_width=True)
            except Exception as e:
                st.error(str(e))
    elif submitted:
        st.warning("Please enter an image description first.")

# ── BLOG GENERATOR ──────────────────────────────────────────────────────────────
elif menu == "Blog Generator":
    st.markdown('<div class="tool-heading">✍️  Blog Generator</div>', unsafe_allow_html=True)
    with st.form("blog_form"):
        topic = st.text_input("BLOG TOPIC", placeholder="The future of renewable energy in Africa…")
        st.markdown('<div class="hint-text">Press Enter to generate</div>', unsafe_allow_html=True)
        submitted = st.form_submit_button("Generate Blog Post →")
    if submitted and topic.strip():
        prompt = f"You are a professional blog writer.\n\nWrite a beginner-friendly blog post about:\n{topic}\n\nRequirements:\n- Clear headings\n- Professional tone\n- Real-world examples\n- Conclusion section\n- Approximately 500 words"
        with st.spinner("Writing your blog post…"):
            result = generate_text(prompt)
        st.markdown('<div class="output-label">Blog post</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="output-card">{result}</div>', unsafe_allow_html=True)
    elif submitted:
        st.warning("Please enter a blog topic first.")

# ── SOCIAL MEDIA GENERATOR ──────────────────────────────────────────────────────
elif menu == "Social Media Generator":
    st.markdown('<div class="tool-heading">📱  Social Media Generator</div>', unsafe_allow_html=True)
    with st.form("social_form"):
        topic = st.text_input("POST TOPIC", placeholder="Launching our new AI-powered analytics dashboard…")
        st.markdown('<div class="hint-text">Press Enter to generate</div>', unsafe_allow_html=True)
        submitted = st.form_submit_button("Generate Posts →")
    if submitted and topic.strip():
        prompt = f"Create social media content for:\n{topic}\n\nDeliver:\n1. LinkedIn post (150-200 words)\n2. Instagram caption (60-80 words)\n3. 10 relevant hashtags\n\nTone: Professional and engaging"
        with st.spinner("Crafting your social content…"):
            result = generate_text(prompt)
        st.markdown('<div class="output-label">Social media content</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="output-card">{result}</div>', unsafe_allow_html=True)
    elif submitted:
        st.warning("Please enter a post topic first.")

# ── PROMPT OPTIMIZER ────────────────────────────────────────────────────────────
elif menu == "Prompt Optimizer":
    st.markdown('<div class="tool-heading">⚡  Prompt Optimizer</div>', unsafe_allow_html=True)
    with st.form("optimizer_form"):
        weak_prompt = st.text_area("YOUR WEAK PROMPT", placeholder="Write me a blog post about dogs…", height=110)
        st.markdown('<div class="hint-text">Ctrl + Enter to optimize</div>', unsafe_allow_html=True)
        submitted = st.form_submit_button("Optimize Prompt →")
    if submitted and weak_prompt.strip():
        optimization_prompt = f"You are a prompt engineering expert.\n\nImprove this prompt:\n{weak_prompt}\n\nReturn:\n1. Optimized prompt\n2. Why it is better\n3. Example improvements"
        with st.spinner("Optimizing your prompt…"):
            result = generate_text(optimization_prompt)
        st.markdown('<div class="output-label">Optimized result</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="output-card">{result}</div>', unsafe_allow_html=True)
    elif submitted:
        st.warning("Please enter a prompt to optimize first.")