# Customer Support Agent

Multi-agent customer support system with ticket classification, response generation, and escalation

## Agents

- **Classifier**: Classifier Agent\n- **Responder**: Responder Agent\n- **Escalator**: Escalator Agent

## Quick Start

### Installation

```bash
# Clone and setup
git clone <repo>
cd agent_support_prod

# Install dependencies
pip3 install -r requirements.txt

# Run tests
pytest test.py -v

# Start server
python3 main.py
```

### API Usage

**Health Check:**
```bash
curl http://localhost:8000/health
```

**List Agents:**
```bash
curl http://localhost:8000/agents
```

**Process Task:**
```bash
curl -X POST http://localhost:8000/process \
  -H "Content-Type: application/json" \
  -d '{"input": "your task", "agent": "classifier"}'
```

**Batch Process:**
```bash
curl -X POST http://localhost:8000/batch \
  -H "Content-Type: application/json" \
  -d '[{"input": "task 1", "agent": "classifier"}, {"input": "task 2", "agent": "classifier"}]'
```

## Deployment

### Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python3", "main.py"]
```

### Railway/Render

```yaml
build:
  builder: python
  pythonVersion: 3.11

env:
  PORT: 8000

run: python3 main.py
```

## Testing

```bash
pytest test.py -v --cov
```

Expected output:
- ✅ Health check
- ✅ Agent listing
- ✅ Task processing
- ✅ Error handling
- ✅ Batch processing

## Development

See `main.py` for agent routing logic.

TODO:
- [ ] Integrate Claude API for intelligent routing
- [ ] Add persistence layer (PostgreSQL)
- [ ] Add authentication
- [ ] Add rate limiting

## License

MIT
