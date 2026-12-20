
# AI Study Buddy – Intelligent AI Learning Assistant

An AI-powered learning assistant designed to help students understand difficult concepts, summarize study materials, and evaluate their knowledge through automatically generated quizzes.

Built using Python, Google Gemini API, and Gradio.

## About the Project

Students often spend significant time understanding complex topics, preparing notes, and creating practice questions.

AI Study Buddy brings these learning activities together in one application using Generative AI.

The application provides three major learning features:

1. **Topic Explanation:** Explains complex concepts in a simple and student-friendly manner.
2. **Notes Summarization:** Converts lengthy study materials into concise and meaningful summaries.
3. **Quiz Generation:** Generates practice questions from study content to help students evaluate their understanding.

## Key Features

### 1. AI Topic Explainer
- Explains difficult academic concepts.
- Provides easy-to-understand explanations.
- Supports interactive learning.

### 2. Intelligent Notes Summarizer
- Summarizes lengthy study notes.
- Extracts important information.
- Helps students revise efficiently.

### 3. AI Quiz Generator
- Generates questions from study material.
- Supports self-assessment and revision.
- Encourages active learning.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI Model/API | Google Gemini API |
| User Interface | Gradio |
| Development Environment | Google Colab |
| Notebook | Jupyter Notebook |
| Version Control | Git & GitHub |

## Project Structure

```text
AI-Study-Buddy/
│
├── AI_Study_Buddy_Final.ipynb
├── app.py
├── requirements.txt
├── AI_TOOLS_LOG.md
├── application.png
├── .gitignore
├── .env.example
└── README.md
```

## How It Works

1. The user selects a learning feature.
2. The user provides a topic or study material.
3. The application processes the input.
4. The Google Gemini API generates an appropriate response.
5. The application displays the result through its user interface.

## Getting Started

### Requirements

- A Google account
- Google Colab
- A Google Gemini API key
- Internet connection

### Run Using Google Colab

1. Open the project repository on GitHub.
2. Open `AI_Study_Buddy_Final.ipynb`.
3. Click **Open in Colab** (or download the notebook and upload it to Colab).
4. Configure your Gemini API key in Colab Secrets using the name:

   `GEMINI_API_KEY`

5. Enable notebook access to the secret.
6. Run the notebook cells in sequence.
7. Launch the application and explore its three features.

### API Key Security

The Gemini API key must never be committed to GitHub.

For Google Colab, use Colab Secrets to store the API key securely.

The `.env.example` file is provided as a configuration reference.

## Application Screenshot

![AI Study Buddy Application](application.png)

## Future Enhancements

- PDF document upload and processing.
- Personalized learning recommendations.
- Difficulty-based quiz generation.
- Progress tracking and performance analysis.
- Flashcard generation.

## Learning Outcomes

Through this project, the following concepts were explored:

- Python application development.
- Generative AI integration.
- Prompt engineering.
- API integration.
- Interactive application development.
- GitHub version control and project documentation.

## Author

**Aishik Ghorai**

B.Sc. Computer Science

GitHub: [@me-aishik](https://github.com/me-aishik)

---

*AI Study Buddy – Making learning smarter, simpler, and more interactive.*
