# Vulcan-VLLM-Gateway

A production-ready gateway for vLLM with structured outputs, intelligent routing, and OpenAI-compatible API. Built for high-throughput LLM serving.

## Features

- **Structured Outputs**: JSON schema validation and response formatting
- **Intelligent Routing**: Route requests to optimal model instances
- **OpenAI-Compatible**: Drop-in replacement for OpenAI API
- **High Performance**: Built on FastAPI with async/await
- **Monitoring**: Built-in metrics and observability
- **Kubernetes Ready**: Helm charts included

## Architecture

- **server/**: FastAPI gateway server
- **router/**: Request routing logic
- **clients/ts/**: TypeScript client library
- **examples/**: Usage examples
- **benchmarks/**: Performance benchmarks
- **helm/**: Kubernetes deployment charts

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Start server
uvicorn server.main:app --host 0.0.0.0 --port 8000

# Run benchmarks
python benchmarks/latency_test.py
```

## Configuration

See `server/config.yaml` for configuration options.

## License

MIT

