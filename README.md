# AI Content Studio

![App Banner](assets/screenshots/home_page.png)

## Overview

AI Content Studio is a multi-tool AI web application built with Streamlit.  
The application allows users to generate:

- AI-generated blog posts
- Social media captions
- Optimized prompts
- AI-generated images

The project demonstrates practical integration of modern generative AI services into a deployable web application.

---

# Features

## Blog Generator
Generate long-form blog content from a short topic or idea.

## Social Media Generator
Generate short-form social media content optimized for engagement.

## Prompt Optimizer
Improve vague prompts into clearer and more effective AI prompts.

## AI Image Generator
Generate AI-created images from natural language descriptions.

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend web application framework |
| Groq API | AI text generation |
| Pollinations AI | AI image generation |
| Requests | API communication |
| Python Dotenv | Environment variable management |

---

# Architecture

```text
User Input
    ↓
Streamlit Frontend
    ↓
Utility Layer
    ↓
Groq API / Pollinations API
    ↓
Generated Content Returned
```

---

# Project Structure

```text
ai-content-studio/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── utils/
│   ├── groq_utils.py
│   └── image_utils.py
```

---

# Installation

## Clone Repository

```bash
git clone YOUR_REPOSITORY_URL
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

---

## Run Application

```bash
streamlit run app.py
```

---

# Deployment

The application can be deployed using:

- GitHub
- Streamlit Community Cloud

---

# Prompt Engineering Strategy

The application uses task-specific prompts for:

- Blog generation
- Social media content generation
- Prompt optimization

Prompts are designed to:
- improve response quality
- maintain structure
- improve clarity
- guide formatting and tone

---

# Challenges Solved

During development several technical issues were resolved:

- Gemini API quota limitations
- Unsupported inference providers
- Model deprecations
- API endpoint failures
- Transformer pipeline compatibility issues
- Deployment preparation challenges

---

# Future Improvements

Potential future upgrades include:

- Downloadable outputs
- Chat-style interface
- Multiple AI model support
- User authentication
- Database integration
- Content history
- Dark mode UI
- Prompt templates

---

# Author

Monwwabisi
