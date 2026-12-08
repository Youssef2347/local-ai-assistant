
import gradio as gr
import requests

# =====================================
# Configuration
# =====================================

MODEL_NAME = "qwen2.5-coder:1.5b"

OLLAMA_API = "http://localhost:11434/api/generate"


# =====================================
# Generate AI Response
# =====================================

def generate_response(prompt):

    if not prompt.strip():
        return "Please enter a prompt."

    try:

        payload = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            OLLAMA_API,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        return result.get(
            "response",
            "No response generated."
        )

    except requests.exceptions.ConnectionError:

        return (
            "Error: Cannot connect to Ollama. "
            "Make sure Ollama is running."
        )

    except requests.exceptions.Timeout:

        return "Error: The model took too long to respond."

    except Exception as e:

        return f"An error occurred: {str(e)}"


# =====================================
# Create Gradio Interface
# =====================================

demo = gr.Interface(

    fn=generate_response,

    inputs=gr.Textbox(
        lines=5,
        label="Your Coding Prompt",
        placeholder="Ask me to write or explain code..."
    ),

    outputs=gr.Textbox(
        lines=12,
        label="AI Generated Response"
    ),

    title="Local AI Coding Assistant",

    description=(
        "A local AI coding assistant powered by "
        "Qwen2.5-Coder and Ollama."
    ),

    examples=[
        "Write a Python function to reverse a string.",
        "Explain the difference between a list and tuple.",
        "Write a function to calculate factorial."
    ]
)


# =====================================
# Launch Application
# =====================================

if __name__ == "__main__":
    demo.launch()
