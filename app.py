# app.py
import streamlit as st
import os
import sys
from dotenv import load_dotenv
from groq import Groq
import prompts

# Load environment variables from .env
load_dotenv()

# App Configuration
st.set_page_config(
    page_title="Social Media Content Generator",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling (CSS)
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');
    
    /* Main settings */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    .main-title {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        background: linear-gradient(135deg, #FF3366 0%, #FF6633 50%, #FFCC33 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        margin-bottom: 0.2rem;
    }
    
    .subtitle {
        font-size: 1.15rem;
        color: #7A869A;
        margin-bottom: 2rem;
    }
    
    /* Glassmorphism containers */
    .premium-container {
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.08);
    }
    
    /* Metrics / counter badges */
    .metric-badge {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 8px;
    }
    
    .badge-green {
        background-color: rgba(40, 167, 69, 0.15);
        color: #28a745;
        border: 1px solid rgba(40, 167, 69, 0.3);
    }
    
    .badge-yellow {
        background-color: rgba(255, 193, 7, 0.15);
        color: #ffc107;
        border: 1px solid rgba(255, 193, 7, 0.3);
    }
    
    .badge-red {
        background-color: rgba(220, 53, 69, 0.15);
        color: #dc3545;
        border: 1px solid rgba(220, 53, 69, 0.3);
    }
    
    /* Button custom hover animations */
    .stButton>button {
        background: linear-gradient(135deg, #6C5DD3 0%, #8C7CFF 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.6rem 1.8rem !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(108, 93, 211, 0.3) !important;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(108, 93, 211, 0.5) !important;
    }
    
    /* Headers styled */
    h3 {
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
    }
    
    /* Custom divider line */
    .premium-divider {
        height: 2px;
        background: linear-gradient(90deg, rgba(108,93,211,0.2) 0%, rgba(255,51,102,0.2) 50%, rgba(255,204,51,0) 100%);
        margin: 1.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR: CONFIGURATION -----------------
st.sidebar.markdown(f"## ⚙️ Configuration")

# Get Groq API key from .env or session state
env_key = os.getenv("GROQ_API_KEY", "")
api_key = st.sidebar.text_input(
    "Groq API Key:",
    value=st.session_state.get("groq_api_key", env_key),
    type="password",
    help="Get a free key from console.groq.com"
)

# Store API key in session state
st.session_state["groq_api_key"] = api_key

# Select Model
model_options = {
    "Llama 3.3 70B (Recommended)": "llama-3.3-70b-versatile",
    "Llama 3.1 8B (Super Fast)": "llama-3.1-8b-instant",
    "Qwen 3.6 27B": "qwen/qwen3.6-27b",
    "GPT OSS 120B": "openai/gpt-oss-120b"
}
selected_model_name = st.sidebar.selectbox("Select Model:", list(model_options.keys()))
model_id = model_options[selected_model_name]

# LLM Parameters
temperature = st.sidebar.slider(
    "Creativity / Temperature:",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.05,
    help="Higher values make output more creative, lower values make it more structured and focused."
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
    ### About Prompt Engineering
    This app uses **role-based system prompts**, **structured inputs**, and **formatting rules** to optimize results from open LLMs hosted on Groq.
    
    *Open the **'Engineered Prompt'** tab after generating to see what was sent to the model!*
    """
)

# ----------------- MAIN TITLE -----------------
st.markdown('<div class="main-title">SocialMedia.AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Premium Social Media Content Generator Powered by Prompt Engineering & Groq Cloud</div>', unsafe_allow_html=True)
st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)

# ----------------- APP COLUMNS -----------------
col_input, col_output = st.columns([1, 1.2], gap="large")

# ----------------- COLUMN 1: USER INPUTS -----------------
with col_input:
    st.markdown("### ✍️ Generate Content")
    
    # Mode Toggle
    gen_mode = st.radio("What are we generating today?", ["Write from Scratch", "Optimize / Polish Existing Post"], horizontal=True)
    
    # Core Content Input
    if gen_mode == "Write from Scratch":
        topic = st.text_area(
            "What is the topic or core message?",
            placeholder="e.g., Sharing key lessons learned while deploying machine learning models to production. Explain how model drift occurs and how to monitor it.",
            height=120
        )
    else:
        topic = st.text_area(
            "Paste your draft to rewrite/optimize:",
            placeholder="Paste your rough draft here...",
            height=120
        )
        
    # Tone and Target Audience
    col_sub1, col_sub2 = st.columns(2)
    with col_sub1:
        tone = st.selectbox(
            "Tone of Voice:",
            [
                "Professional",
                "Casual / Conversational",
                "Witty / Humorous",
                "Energetic / Hype",
                "Inspirational / Storytelling",
                "Educational / Academic",
                "Persuasive / Sales"
            ]
        )
    with col_sub2:
        audience = st.text_input(
            "Target Audience:",
            placeholder="e.g., Software Engineers, Founders"
        )
        
    # Keywords
    keywords_raw = st.text_input(
        "Keywords to include (comma separated):",
        placeholder="e.g., MLOps, software design, data science"
    )
    keywords = [kw.strip() for kw in keywords_raw.split(",") if kw.strip()]
    
    # Custom Goal
    goal = st.text_input(
        "Main Goal of the Post:",
        placeholder="e.g., Drive newsletter signups, increase discussion in comments"
    )
    
    # Toggle Switches & Controls
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        include_emojis = st.checkbox("Include Emojis", value=True)
    with col_t2:
        include_cta = st.checkbox("Include Call to Action", value=True)
        
    custom_cta = ""
    if include_cta:
        custom_cta = st.text_input("Custom CTA (Leave blank for auto-generated CTA):", placeholder="e.g., Join our newsletter at link.com")
        
    custom_rules = st.text_area(
        "Any custom rules or styles? (Optional):",
        placeholder="e.g., Do not use hashtags. Use a metaphor. Keep it short.",
        height=68
    )

    # Generation Button
    generate_all = st.button("🚀 Generate Social Content")

# ----------------- COLUMN 2: GENERATION & OUTPUTS -----------------
with col_output:
    st.markdown("### 📱 Social Media Outputs")
    
    if not api_key:
        st.warning("🔑 Please enter your Groq API Key in the sidebar to start generating.")
    elif not topic:
        st.info("💡 Write a topic or paste a draft in the left column and click Generate.")
    
    if api_key and topic and generate_all:
        # Initialize Groq client
        try:
            client = Groq(api_key=api_key)
        except Exception as e:
            st.error(f"Failed to initialize Groq Client: {e}")
            st.stop()
            
        platforms = ["LinkedIn", "Twitter/X (Thread)", "Instagram", "Facebook"]
        
        # Tabs for different platforms
        tabs = st.tabs(platforms)
        
        for idx, platform in enumerate(platforms):
            with tabs[idx]:
                with st.spinner(f"Generating optimized post for {platform}..."):
                    # Apply Prompt Engineering logic
                    system_prompt = prompts.get_system_prompt(platform, tone, custom_rules)
                    user_prompt = prompts.get_user_prompt(
                        topic=topic,
                        keywords=keywords,
                        audience=audience,
                        goal=goal,
                        include_emojis=include_emojis,
                        include_cta=include_cta,
                        cta_custom=custom_cta
                    )
                    
                    try:
                        # Make Groq API Call
                        completion = client.chat.completions.create(
                            model=model_id,
                            messages=[
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": user_prompt}
                            ],
                            temperature=temperature,
                            max_tokens=1500
                        )
                        
                        generated_text = completion.choices[0].message.content.strip()
                        
                        # Display output container
                        st.markdown(f"#### Generated Copy:")
                        
                        # Display content inside a visual code block or raw text container
                        st.text_area(
                            label="Copy ready text:",
                            value=generated_text,
                            height=250,
                            key=f"text_area_{platform.lower()}"
                        )
                        
                        # Word and Character Counts
                        char_count = len(generated_text)
                        word_count = len(generated_text.split())
                        
                        # Validate Twitter limits
                        if platform.lower() == "twitter/x (thread)":
                            # Estimate per-tweet limits or show total thread length
                            badge_style = "badge-green" if char_count <= 280 * 6 else "badge-yellow"
                            st.markdown(
                                f'<span class="metric-badge {badge_style}">📝 Character Count: {char_count} (Approx {char_count//280 + 1} tweets)</span>'
                                f'<span class="metric-badge badge-green">🔤 Words: {word_count}</span>',
                                unsafe_allow_html=True
                            )
                        else:
                            st.markdown(
                                f'<span class="metric-badge badge-green">📝 Characters: {char_count}</span>'
                                f'<span class="metric-badge badge-green">🔤 Words: {word_count}</span>',
                                unsafe_allow_html=True
                            )
                        
                        # Prompt Engineering Sub-expander
                        st.markdown("---")
                        with st.expander("🔍 See Engineered Prompt & Metadata"):
                            st.markdown("##### System Role (Persona & Constraints):")
                            st.code(system_prompt, language="markdown")
                            
                            st.markdown("##### Structured User Prompt:")
                            st.code(user_prompt, language="markdown")
                            
                            st.markdown("##### LLM Metadata:")
                            st.json({
                                "API Provider": "Groq Cloud",
                                "Model ID": model_id,
                                "Model Friendly Name": selected_model_name,
                                "Temperature": temperature
                            })
                            
                    except Exception as e:
                        st.error(f"Error communicating with Groq API: {e}")
                        st.info("Check if your API key is correct and valid, or if you've reached your API limits.")
                        
    elif api_key and topic:
        # Initial Placeholder to show what output tabs look like
        st.markdown(
            """
            <div style="padding: 2.5rem; text-align: center; border: 2px dashed rgba(255,255,255,0.1); border-radius: 12px; margin-top: 1rem; color: #7A869A;">
                <h3>Ready to generate</h3>
                <p>Configure your content on the left panel and click the generate button.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
