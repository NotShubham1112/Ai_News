# LLM Setup Guide for Cosmic CoWork AI

This guide explains how to set up a local LLM server for use with Cosmic CoWork AI.

## Option 1: Using Ollama (Recommended - Easiest)

### Installation

#### Windows
1. Download from: https://ollama.ai/download
2. Run the installer
3. Ollama will start automatically

#### macOS
```bash
brew install ollama
ollama serve
```

#### Linux
```bash
curl https://ollama.ai/install.sh | sh
ollama serve
```

### Running Gemma Model

```bash
# Pull Gemma model
ollama pull gemma:7b

# Start server
ollama serve
```

The server will be available at `http://localhost:11434`

To use with Cosmic CoWork AI:
```bash
python run.py --llm-url "http://localhost:11434/v1/chat/completions"
```

---

## Option 2: Using LM Studio

### Installation

1. Download from: https://lmstudio.ai/
2. Install and launch the application
3. Download Gemma 7B model from the search
4. Click "Start Server" button
5. Select Gemma model

Default URL: `http://localhost:1234/v1/chat/completions`

To use with Cosmic CoWork AI:
```bash
python run.py --llm-url "http://localhost:1234/v1/chat/completions"
```

---

## Option 3: Using e2b Sandbox

### Installation

```bash
pip install e2b
```

### Running Gemma

```bash
e2b run -p 8080 --model gemma-7b
```

This creates a cloud sandbox with Gemma running on port 8080.

---

## Option 4: Using Docker

### Docker Compose

Create a `docker-compose.yml`:

```yaml
version: '3.8'

services:
  ollama:
    image: ollama/ollama
    ports:
      - "11434:11434"
    volumes:
      - ollama:/root/.ollama
    environment:
      - OLLAMA_MODELS=/root/.ollama/models

volumes:
  ollama:
```

### Start

```bash
docker-compose up -d

# Pull model in container
docker exec ollama ollama pull gemma:7b

# Start serving
docker exec ollama ollama serve
```

---

## Testing Your LLM Setup

### Quick Test

```python
import requests

# Test LLM connection
response = requests.post(
    'http://localhost:8080/v1/chat/completions',
    json={
        'model': 'gemma-7b',
        'messages': [
            {'role': 'user', 'content': 'Say hello!'}
        ]
    }
)

print(response.json())
```

### Using curl

```bash
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemma-7b",
    "messages": [
      {"role": "user", "content": "Hello!"}
    ]
  }'
```

---

## Troubleshooting

### Connection Refused
- Ensure LLM server is running
- Check port is accessible: `netstat -an | grep 8080`
- Verify firewall settings

### Model Not Found
- Pull model first: `ollama pull gemma:7b`
- Check available models: `ollama list`

### Out of Memory
- Use a smaller model: `gemma:2b`
- Reduce max_tokens in requests
- Increase system RAM or use cloud service

### Performance Issues
- Use quantized models (smaller/faster)
- Reduce batch size
- Use GPU acceleration if available

---

## Recommended Models

### For Speed (Less Accurate)
- `gemma:2b` – 2 billion parameters
- `mistral:latest` – Fast and good quality

### For Quality (Slower)
- `gemma:7b` – 7 billion parameters
- `neural-chat` – Good all-around

### For Production
- `yi:34b` – Powerful but needs GPU
- `openchat` – Well-optimized

---

## Advanced: Custom Model

To use a custom or different model:

```bash
python run.py --llm-url "http://localhost:8080/v1/chat/completions"
```

The system will auto-detect the model available at the endpoint.

---

## Fallback Behavior

If LLM is unavailable, Cosmic CoWork AI will:
1. Retry 3 times with exponential backoff
2. Fall back to simple article summarization
3. Generate basic insights from article titles
4. Still generate and push README successfully

This ensures the pipeline never fails completely!
