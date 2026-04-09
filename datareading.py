import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
import base64
import json
import logging
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
import requests
from pypdf import PdfReader

load_dotenv()
key = os.getenv("API_KEY")

print(f"Loaded API Key: {key}")

client = OpenAI(api_key=key)

response = client.chat.completions.create(
  model="gpt-4o",
  messages=[{"role": "user", "content": "data.pdf"}]
)
print(response.choices[0].message.content)

def read_pdf_metadata(path: Path) -> dict:
  reader = PdfReader(str(path))
  meta = reader.metadata or {}

  # pypdf metadata keys are prefixed with '/' e.g. '/Title'
  def clean(key: str) -> str:
    return str(meta.get(f"/{key}", "") or "").strip()

def encode_pdf_base64(path: Path) -> str:
  raw_bytes = path.read_bytes()
  return base64.b64encode(raw_bytes).decode("utf-8")

if __name__ == "__main__":
  main()