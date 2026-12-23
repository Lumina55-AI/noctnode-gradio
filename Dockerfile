FROM ghcr.io/lumina55-ai/noctnode-python:3.12-ubuntu24.04-r4

RUN python -m venv /opt/gradio \
 && /opt/gradio/bin/pip install --no-cache-dir gradio==6.34.0 \
 && /opt/gradio/bin/pip check

COPY demo.py /opt/gradio/demo.py
LABEL org.opencontainers.image.source="https://github.com/Lumina55-AI/noctnode-gradio"
