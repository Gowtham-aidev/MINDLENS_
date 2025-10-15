
from typing import List, Dict, Any
from config import LLM_BACKEND, OLLAMA_MODEL, OPENAI_MODEL, GEMINI_MODEL, OPENAI_API_KEY, GEMINI_API_KEY
import os

def summarize_hits(query: str, hits: List[Dict[str, Any]]) -> str:
    if LLM_BACKEND == "ollama":
        try:
            import requests, json
            prompt = _build_prompt(query, hits)
            r = requests.post("http://localhost:11434/api/generate",
                              json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False}, timeout=30)
            if r.ok:
                data = r.json()
                return data.get("response", "").strip()
        except Exception as e:
            pass
    elif LLM_BACKEND == "openai" and OPENAI_API_KEY:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=OPENAI_API_KEY)
            prompt = _build_prompt(query, hits)
            resp = client.chat.completions.create(model=OPENAI_MODEL,
                                                  messages=[{"role": "user", "content": prompt}])
            return resp.choices[0].message.content.strip()
        except Exception:
            pass
    elif LLM_BACKEND == "gemini" and GEMINI_API_KEY:
        try:
            import google.generativeai as genai
            genai.configure(api_key=GEMINI_API_KEY)
            model = genai.GenerativeModel(GEMINI_MODEL)
            prompt = _build_prompt(query, hits)
            out = model.generate_content(prompt)
            return (out.text or "").strip()
        except Exception:
            pass
    # Fallback: simple extractive style
    lines = [f"Query: {query}", "", "Top matches:"]
    for i, h in enumerate(hits, 1):
        lines.append(f"{i}. [{h.get('date')}] {h.get('text')}")
        emo = ", ".join(h.get("emotions", []))
        tags = ", ".join(h.get("tags", []))
        lines.append(f"   emotions: {emo} | sentiment: {h.get('sentiment')} | tags: {tags}")
    return "\n".join(lines)

def _build_prompt(query: str, hits: List[Dict[str, Any]]) -> str:
    context = ""
    for h in hits:
        context += f"- [{h.get('date')}] {h.get('text')} (emotions: {', '.join(h.get('emotions', []))}; tags: {', '.join(h.get('tags', []))}; sentiment: {h.get('sentiment')})\n"
    return f"""You are MindLens, an empathetic diary assistant.
User's query: {query}

Given the diary excerpts below, write a short, coherent answer that cites dates and patterns
(e.g., recurring anxiety about deadlines). Be concise and helpful.

Excerpts:
{context}

Answer:
"""
