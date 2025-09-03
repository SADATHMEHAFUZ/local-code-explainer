# 🧠 Code Explainer with Local LLM

A simple Python GUI app that explains code using a locally running LLM (like `codellama`) via [Ollama](https://ollama.com/).

Built with:
- 🐍 Python + Tkinter for GUI
- 🧠 Ollama with Code LLaMA model
- ⚙️ Subprocess for local model inference

---

## 📸 Screenshot

> _(Optional: Add a screenshot of the GUI here)_  
> Example:  
> ![screenshot](screenshot.png)

---

## 📁 Project Structure

code-explainer/
├── main.py # Main GUI application
├── backend/
│ ├── explain.py # Function to run code explanation using Ollama
│ └── init.py # Makes backend a package (optional but recommended)
└── README.md


---

## 🚀 How to Run

### 1. Clone or Download

```bash
git clone https://github.com/your-username/code-explainer.git
cd code-explainer

2. Install Python (if not already)

Ensure Python 3.6+ is installed:

python --version

3. Install Ollama

Download and install Ollama from the official site.
Once installed, pull the model:

ollama run codellama

This ensures the codellama model is available.
4. Run the App

python main.py