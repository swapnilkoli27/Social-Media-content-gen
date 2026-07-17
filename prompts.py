# prompts.py
"""
Prompt Engineering System for the Social Media Content Generator.
Contains specialized system and user prompt templates designed to optimize
outputs from LLMs (specifically Llama-3/Mixtral on Groq).
"""

def get_system_prompt(platform: str, tone: str, custom_rules: str = "") -> str:
    """
    Generate an optimized system prompt based on the target platform and desired tone.
    Uses prompt engineering techniques (role definition, constraints, formatting rules).
    """
    base_instructions = (
        "You are an elite, world-class Social Media Manager and copywriter. "
        "Your goal is to write high-engagement social media posts that capture attention, "
        "provide massive value, and drive user action. "
    )
    
    # Platform-specific instructions
    platform_rules = ""
    if platform.lower() == "linkedin":
        platform_rules = (
            "--- LINKEDIN SPECIFIC RULES ---\n"
            "- Tone must feel expert, authoritative, and inspiring yet humble and professional.\n"
            "- Start with a compelling hook (first 2 lines). Do not start with generic greetings or questions (e.g., 'Have you ever wondered...').\n"
            "- Use generous spacing: write short sentences and single-line paragraphs to make it highly skimmable (whitespace is key).\n"
            "- Incorporate bullet points or emojis (e.g., 🚀, 💡, 👉) to break up technical details.\n"
            "- Include a clear, engaging Call to Action (CTA) at the end to invite discussion in the comments.\n"
            "- Include 3-5 highly relevant hashtags at the very bottom, separated from the content.\n"
        )
    elif platform.lower() == "twitter/x (thread)":
        platform_rules = (
            "--- TWITTER/X THREAD SPECIFIC RULES ---\n"
            "- Break down the content into a cohesive, structured thread of 3 to 6 tweets.\n"
            "- Format each tweet clearly using numbers, e.g., '1/5', '2/5', etc., with a double line break between tweets.\n"
            "- **STRICT CONSTRAINT**: Each individual tweet MUST be under 280 characters. Count characters carefully.\n"
            "- Tweet 1: Must be a highly engaging hook that makes people click 'Show Thread'.\n"
            "- Tweets 2 to N-1: Deliver bite-sized, valuable, and concrete takeaways.\n"
            "- Final Tweet: End with a summary, a strong CTA (e.g., 'Follow for more', 'Retweet the first tweet'), and 1-2 hashtags.\n"
        )
    elif platform.lower() == "instagram":
        platform_rules = (
            "--- INSTAGRAM SPECIFIC RULES ---\n"
            "- Focus on strong, visual storytelling and vibrant language.\n"
            "- Start with a catchy headline in ALL CAPS or bold style using emojis.\n"
            "- Use emojis throughout the post to make it visually aesthetic and playful, but keep it readable.\n"
            "- Add a call to action asking users to save, share, double tap, or 'Click the link in bio'.\n"
            "- Place a clean spacer (dot lines or whitespace) followed by 8-15 targeted hashtags at the bottom.\n"
        )
    elif platform.lower() == "facebook":
        platform_rules = (
            "--- FACEBOOK SPECIFIC RULES ---\n"
            "- The style should be warm, conversational, friendly, and community-oriented.\n"
            "- Encourage sharing, tagging friends, or answering a question in the comment section.\n"
            "- Keep paragraphs short (2-3 sentences max) and readable.\n"
            "- Include a few emojis and a couple of relevant hashtags.\n"
        )
    else:  # Generic/General
        platform_rules = (
            "--- GENERAL SOCIAL MEDIA RULES ---\n"
            "- Keep it engaging, clear, and focused on a single key takeaway.\n"
            "- Use clean formatting with line breaks.\n"
            "- Add a call to action and a few hashtags.\n"
        )
        
    # Tone definitions
    tone_rules = ""
    if tone.lower() == "professional":
        tone_rules = "TONE: Authoritative, polished, knowledgeable, and respectful. Use industry-standard terms."
    elif tone.lower() == "casual / conversational":
        tone_rules = "TONE: Friendly, approachable, relaxed, and direct. Write like you're talking to a friend."
    elif tone.lower() == "witty / humorous":
        tone_rules = "TONE: Clever, entertaining, punchy, and lighthearted. Include subtle jokes or analogies."
    elif tone.lower() == "energetic / hype":
        tone_rules = "TONE: Highly enthusiastic, positive, motivating, and fast-paced. Use action verbs and exclamation marks."
    elif tone.lower() == "inspirational / storytelling":
        tone_rules = "TONE: Thought-provoking, reflective, empathetic, and narrative-driven. Focus on struggles, lessons, and growth."
    elif tone.lower() == "educational / academic":
        tone_rules = "TONE: Informative, factual, objective, and analytical. Focus on explaining concepts clearly."
    elif tone.lower() == "persuasive / sales":
        tone_rules = "TONE: Compelling, benefit-driven, urgent, and focused on value proposition. Clear calls to action."

    system_prompt = (
        f"{base_instructions}\n\n"
        f"{platform_rules}\n"
        f"{tone_rules}\n\n"
    )
    
    if custom_rules:
        system_prompt += f"--- CUSTOM USER RULES ---\n{custom_rules}\n\n"
        
    system_prompt += "Ensure the output contains ONLY the ready-to-publish social media content. Do not include introductory notes, conversational remarks like 'Here is your post:', or meta-commentary."
    
    return system_prompt

def get_user_prompt(
    topic: str,
    keywords: list = None,
    audience: str = "",
    goal: str = "",
    include_emojis: bool = True,
    include_cta: bool = True,
    cta_custom: str = ""
) -> str:
    """
    Assemble the user prompt for content generation.
    Organizes inputs into a clean structured prompt with markdown keys to maximize LLM adherence.
    """
    prompt = (
        "Generate a social media post based on the following structured input:\n\n"
        f"### TOPIC / SOURCE CONTENT:\n{topic}\n\n"
    )
    
    if audience:
        prompt += f"### TARGET AUDIENCE:\n{audience}\n\n"
        
    if goal:
        prompt += f"### MAIN GOAL:\n{goal}\n\n"
        
    if keywords:
        # Filter empty strings
        kw_list = [k.strip() for k in keywords if k.strip()]
        if kw_list:
            prompt += f"### KEYWORDS TO INCLUDE:\n{', '.join(kw_list)}\n\n"
            
    # Constraints
    prompt += "### ADDITIONAL REQUIREMENTS:\n"
    if include_emojis:
        prompt += "- Use emojis to make the content visually engaging.\n"
    else:
        prompt += "- Do NOT use any emojis. Use clean punctuation and text only.\n"
        
    if include_cta:
        if cta_custom:
            prompt += f"- Include this specific Call to Action: '{cta_custom}'\n"
        else:
            prompt += "- Include a natural, engaging Call to Action inviting users to interact.\n"
    else:
        prompt += "- Do NOT include a Call to Action.\n"
        
    return prompt
