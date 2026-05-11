import streamlit as st
from utils.groq_utils import generate_text
from utils.image_utils import generate_image
from utils.prompt_optimizer import optimize_image_prompt
from PIL import Image
import io

st.set_page_config(
    page_title="AI Content Studio",
    layout="wide"
)

st.title("AI Content Studio")
st.subheader("Multimodal AI Productivity Platform")

menu = st.sidebar.selectbox(
    "Choose Tool",
    [
        "Image Generator",
        "Blog Generator",
        "Social Media Generator",
        "Prompt Optimizer"
    ]
)

# IMAGE GENERATOR
if menu == "Image Generator":

    st.header("AI Image Generator")

    prompt = st.text_area(
        "Describe the image you want"
    )

    optimize = st.checkbox(
        "Optimize Prompt Automatically",
        value=True
    )

    if st.button("Generate Image"):

        final_prompt = prompt

        if optimize:
            final_prompt = optimize_image_prompt(prompt)

        st.subheader("Final Prompt")
        st.code(final_prompt)

        with st.spinner("Generating image..."):

            try:
                
                image_bytes = generate_image(final_prompt)

                image = Image.open(io.BytesIO(image_bytes))

                st.image(
                    image,
                    caption="Generated Image",
                    use_container_width=True
                )
            
            except Exception as e:
                
                st.error(str(e))

# BLOG GENERATOR
elif menu == "Blog Generator":

    st.header("AI Blog Generator")

    topic = st.text_input("Blog Topic")

    if st.button("Generate Blog"):

        prompt = f"""
You are a professional blog writer.

Write a beginner-friendly blog post about:
{topic}

Requirements:
- clear headings
- professional tone
- real-world examples
- conclusion section
- approximately 500 words
"""

        result = generate_text(prompt)

        st.write(result)

# SOCIAL MEDIA GENERATOR
elif menu == "Social Media Generator":

    st.header("Social Media Content Generator")

    topic = st.text_input("Post Topic")

    if st.button("Generate Post"):

        prompt = f"""
Create:
1. LinkedIn post
2. Instagram caption
3. 10 hashtags

Topic:
{topic}

Tone:
Professional and engaging
"""

        result = generate_text(prompt)

        st.write(result)

# PROMPT OPTIMIZER
elif menu == "Prompt Optimizer":

    st.header("Prompt Optimization")

    weak_prompt = st.text_area(
        "Enter weak prompt"
    )

    if st.button("Optimize Prompt"):

        optimization_prompt = f"""
You are a prompt engineering expert.

Improve this prompt:
{weak_prompt}

Return:
1. Optimized prompt
2. Why it is better
3. Example improvements
"""

        result = generate_text(optimization_prompt)

        st.write(result)