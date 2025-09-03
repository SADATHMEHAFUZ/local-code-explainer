import subprocess

def explain_code_with_ollama(code: str) -> str:
    prompt = f"Explain this code:\n{code}"
    try:
        result = subprocess.run(
            ["ollama", "run", "codellama", prompt],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            return f"Ollama error:\n{result.stderr.strip()}"
        return result.stdout.strip()
    except FileNotFoundError:
        return "Error: 'ollama' not found. Please make sure it is installed and added to your system PATH."