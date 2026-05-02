# VaakShastra — AI Legal Aid

VaakShastra is a comprehensive AI-powered legal assistant designed specifically for Indian citizens. It empowers users by providing accessible, fast, and multilingual legal guidance. By leveraging advanced generative AI models (both Cloud and Local), VaakShastra helps demystify legal problems and directs users toward right actions seamlessly.

## Features

- **AI Legal Advice:** Describes user rights, identifies relevant IPC sections or acts (RTI, Consumer Protection, POSH), and lists required evidence.
- **Multilingual Support:** Interact effortlessly in English, Hindi, Tamil, and Telugu.
- **Severity Rating System:** Automatically assesses if your issue is LOW (self-resolvable), MEDIUM (needs a legal notice), or HIGH (urgent lawyer required).
- **Formal Document Drafts:** Generates FIRs and complaint letters dynamically.
- **Multi-Model AI Support:** Toggle between lightning-fast Cloud AI (Gemini 2.5 Flash) and privacy-first Local AI models via Ollama (Llama 3, GPT-OSS).
- **Voice Input:** Use your microphone to describe the issue hands-free.
- **DLSA Finder:** Locate your nearest District Legal Services Authority (DLSA) map via geolocation.
- **Secure & Private:** Stores case histories locally on your device in your browser. Dark mode is also supported!

## Setup and Installation

VaakShastra is an un-bundled, pure frontend application utilizing React via CDN, meaning there's absolutely zero build step required.

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/vaakshastra.git
cd vaakshastra
```

### 2. Running Locally
You can use the provided Python script to serve the application locally with caching disabled, ensuring quick updates during development.

From the `vaakshastra` directory, run:
```bash
python serve.py
```
Then visit `http://localhost:5500` in your web browser.

### 3. Setting Up Ollama (Optional but Recommended for Privacy)
To use local Llama3 or GPT-OSS models without sending your data to the cloud:
1. Install [Ollama](https://ollama.com/).
2. Start your local Ollama server and allow cross-origin requests by running:
   ```bash
   # On Windows (PowerShell)
   $env:OLLAMA_ORIGINS="*"
   ollama serve
   ```
3. Pull the required models:
   ```bash
   ollama pull llama3
   ```

## Tech Stack
- **Frontend Core:** HTML5, CSS3, ES6+ JavaScript
- **Framework:** React 18 & Babel (served over CDN for zero-build setup)
- **Styling:** Tailwind CSS (via CDN)
- **APIs:** Gemini API, local Ollama API
- **PDF Generation:** jsPDF
