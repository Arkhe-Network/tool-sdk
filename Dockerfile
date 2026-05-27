FROM ghcr.io/ggml-org/llama.cpp:server
COPY arkhe-os.gguf /models/arkhe-os.gguf
ENTRYPOINT ["llama-server", "-m", "/models/arkhe-os.gguf", "--host", "0.0.0.0", "--port", "8080"]
