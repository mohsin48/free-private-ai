# llama.cpp

Repository: https://github.com/ggml-org/llama.cpp

llama.cpp is an efficient C/C++ implementation for running supported language models, commonly in GGUF format.

## Getting started

Follow the official build instructions for your operating system. Once installed, use the current CLI options documented by the project.

Example (flags may change between versions):

```bash
llama-cli -m ./models/model.gguf -p "Explain local AI in simple terms."
```

## Privacy

Inference can run locally. Network exposure depends on how you build, configure, and expose server mode. Keep local server ports bound to localhost unless you intentionally configure secure remote access.

## Hardware

Quantization and model architecture strongly affect memory use and speed. Check the model card and benchmark on your own hardware.

Docs: https://github.com/ggml-org/llama.cpp
