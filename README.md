# AI-Study-Buddy
AI-powered learning assistant using Google Gemini
# AI Study Buddy 🎓

### AI-Powered Learning Assistant Using Google Gemini

AI Study Buddy is an AI-powered educational assistant designed to help students understand topics, summarize study materials, and practice their knowledge through automatically generated quizzes.

Built using **Python, Google Gemini API, and Gradio**, this project provides a simple and interactive learning experience.

---

## 🚀 Features

AI Study Buddy provides three main functionalities:

### 1. Explain a Topic
- Explains difficult concepts in simple language.
- Provides student-friendly explanations.
- Adapts explanations according to the selected learning level.

### 2. Summarize Notes
- Summarizes lengthy study materials.
- Highlights important concepts and key terms.
- Makes revision easier and faster.

### 3. Generate Quiz
- Automatically generates five quiz questions.
- Provides multiple-choice options.
- Includes answers to help students practice.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini API | AI-powered text generation |
| Google Gen AI SDK | Connecting Python with Gemini |
| Gradio | Interactive web interface |
| Google Colab | Development and testing |
| GitHub | Version control and project hosting |

---

## 🏗️ Project Architecture

The application follows a simple workflow:

1. User enters a topic or study notes.
2. User selects a task and learning level.
3. Python processes the input and creates a suitable prompt.
4. Google Gemini generates the response.
5. Gradio displays the generated result.

**Workflow:**

`User Input → Gradio Interface → Python Processing → Gemini API → AI Response`

---

## 📂 Project Structure

```text
AI-Study-Buddy/
│
├── app.py
├── requirements.txt
├── README.md
├── AI_TOOLS_LOG.md
│
└── screenshots/
    └── application.png
```

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/me-aishik/AI-Study-Buddy.git
```

Move into the project directory:

```bash
cd AI-Study-Buddy
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Get a Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/apikey).
2. Create a Gemini API key.
3. Keep the API key secure.

### Step 4: Configure the API Key

Set your API key as an environment variable.

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

**Linux / macOS:**

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

Never publish your API key in your source code or GitHub repository.

### Step 5: Run the Application

```bash
python app.py
```

**Note:** The current development version was built and tested in Google Colab using Colab Secrets. For local execution, the API-key retrieval code in `app.py` must support environment variables without requiring the Google Colab package.

---

## 💻 Application Interface

The application provides:

- A text input area for entering topics or notes.
- A dropdown menu for selecting the task.
- A dropdown menu for selecting the student level.
- An AI-generated response displayed using Markdown.

### Supported Tasks
