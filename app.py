%%writefile app.py

import os
import gradio as gr
from google import genai
from google.colab import userdata

def get_api_key():
    try:
        return userdata.get("GEMINI_API_KEY")
    except Exception:
        return os.getenv("GEMINI_API_KEY")

def generate_response(user_input, task, level):

    if not user_input.strip():
        return "Please enter a topic or some notes."

    api_key = get_api_key()

    if not api_key:
        return "API key not found. Please check Colab Secrets."

    try:
        client = genai.Client(api_key=api_key)

        if task == "Explain a Topic":
            prompt = f"""
            Explain the following topic to a {level} student.
            Use simple language and examples.

            Topic: {user_input}
            """

        elif task == "Summarize Notes":
            prompt = f"""
            Summarize these notes for a {level} student.
            Include important points and key terms.

            Notes: {user_input}
            """

        else:
            prompt = f"""
            Create 5 quiz questions based on the following topic.
            Include multiple-choice options and answers.
            Difficulty level: {level}

            Topic: {user_input}
            """

        response = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
            contents=prompt
        )

        return response.text or "No response generated."

    except Exception as e:
        return f"Error: {str(e)}"


demo = gr.Interface(
    fn=generate_response,
    inputs=[
        gr.Textbox(
            lines=5,
            label="Enter Topic or Notes",
            placeholder="Example: Explain Machine Learning"
        ),
        gr.Dropdown(
            choices=[
                "Explain a Topic",
                "Summarize Notes",
                "Generate Quiz"
            ],
            value="Explain a Topic",
            label="Choose Your Task"
        ),
        gr.Dropdown(
            choices=[
                "School",
                "College",
                "Beginner",
                "Advanced"
            ],
            value="College",
            label="Student Level"
        )
    ],
    outputs=gr.Markdown(label="AI Generated Response"),
    title="AI Study Buddy",
    description="Your personal AI-powered learning assistant.",
    theme=gr.themes.Soft()
)

if __name__ == "__main__":
    demo.launch()
