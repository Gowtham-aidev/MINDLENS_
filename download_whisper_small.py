#!/usr/bin/env python3
"""
Download Whisper small model locally for offline use with faster-whisper.
The model will be stored under models/small so it can be copied to offline machines.
"""
import os
from pathlib import Path

def main():
    # Use huggingface_hub to download the CTranslate2 model locally
    from huggingface_hub import snapshot_download
    target = Path("models/small")
    target.mkdir(parents=True, exist_ok=True)

    print(f"Downloading Whisper 'small' (faster-whisper) into: {target}")
    # Repo hosting faster-whisper small model
    repo_id = "Systran/faster-whisper-small"
    snapshot_download(
        repo_id=repo_id,
        local_dir=str(target),
        local_dir_use_symlinks=False,
        allow_patterns=["*.bin", "*.json", "*.txt", "model.bin", "config.json", "tokenizer.json", "vocabulary.txt", "*"],
        ignore_patterns=["*.safetensors"],
    )
    (target / ".downloaded").write_text("ok", encoding="utf-8")
    print("Done. Model files are in 'models/small'.")

if __name__ == "__main__":
    main()


