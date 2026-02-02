# End-to-End Speech-to-Text ASR System

A production-ready automatic speech recognition (ASR) system built using
FastAPI, PyTorch, and Hugging Face Transformers.

## Features
- Whisper-based speech recognition
- Real-time inference
- Beam-search decoding
- REST API using FastAPI
- Dockerized deployment

## Tech Stack
- FastAPI
- PyTorch
- Hugging Face Transformers
- Whisper
- Docker

## Run Locally
```bash
uvicorn app.main:app --reload
