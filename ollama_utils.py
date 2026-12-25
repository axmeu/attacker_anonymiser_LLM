#!/usr/bin/env python3
"""Minimal helper for starting a local Ollama server when needed."""

import subprocess
import time
import urllib.request
from pathlib import Path


def ensure_ollama_server(host: str = "http://localhost:11434") -> None:
    host = host.rstrip("/")
    try:
        urllib.request.urlopen(host + "/api/version", timeout=1).close()
        return
    except Exception:
        pass

    with Path("ollama.log").open("a", encoding="utf-8") as log:
        subprocess.Popen(
            ["ollama", "serve"],
            stdout=log,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
    time.sleep(1)
