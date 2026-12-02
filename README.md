# J.A.R.V.I.S – A Local AI-Powered Personal Assistant

J.A.R.V.I.S is a Python-based personal AI assistant powered by Qwen 2.5 7B and Ollama. It uses semantic intelligence to understand user queries, classify their intent, and provide relevant responses through local AI inference and web search.

## Features

- **Local LLM Integration:** Runs Qwen 2.5 7B using Ollama.
- **Semantic Intelligence:** Uses Sentence Transformers for semantic similarity and intent classification.
- **LOCAL / WEB Routing:** Identifies whether a query requires local AI processing or web search.
- **Dynamic Token Allocation:** Adjusts response token limits based on query complexity.
- **Web Search:** Retrieves relevant information using DuckDuckGo.
- **Weather Information:** Integrates with the Open-Meteo API.
- **Date and Time:** Provides date and time information.
- **GPU Acceleration:** Uses PyTorch with CUDA to accelerate semantic classification.

## Technology Stack

- Python
- Qwen 2.5 7B
- Ollama
- PyTorch
- Sentence Transformers
- CUDA
- DuckDuckGo Search
- Open-Meteo API

## Project Structure

```text
J.A.R.V.I.S/
│
├── main.py
├── config.py
├── ollama_client.py
├── intent_classifier.py
├── date_time.py
├── weather.py
├── search.py
├── Modelfile.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.12+
- Ollama
- Qwen 2.5 7B model
- NVIDIA GPU with compatible CUDA-enabled PyTorch (optional for GPU acceleration)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ibrahim0618/JARVIS-AI-Assistant.git
cd JARVIS-AI-Assistant
```

### 2. Install dependencies

Install the Python packages required by the project.

### 3. Download the base model

```bash
ollama pull qwen2.5:7b
```

### 4. Create the JARVIS model

If recreating the custom model, use the included Modelfile:

```bash
ollama create jarvis -f Modelfile.txt
```

### 5. Start Ollama

```bash
ollama serve
```

### 6. Run J.A.R.V.I.S

Open another terminal:

```bash
python main.py
```

## Project Goals

The goal of J.A.R.V.I.S is to build a modular, locally running personal AI assistant while exploring LLM integration, semantic intelligence, API integration, GPU acceleration, and efficient resource management.

## Future Improvements

- Voice recognition
- Text-to-speech
- Desktop GUI
- Windows automation
- Additional assistant capabilities

## Author

**Ibrahim**

GitHub: https://github.com/Ibrahim0618

---

*Built with Python, Ollama, Qwen 2.5 7B and a passion for AI.*