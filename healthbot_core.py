"""Core logic for the RHealth chatbot (Llama-3.1 via HuggingFace)."""

import time

import requests

from i18n import (
    CHATBOT_NAME,
    DANGEROUS_KEYWORDS,
    EMERGENCY_KEYWORDS,
    ERROR_PREFIX,
    SAFETY,
    UI,
    get_system_prompt,
)

HF_MODEL = "meta-llama/Llama-3.1-8B-Instruct:cerebras"
API_URL = "https://router.huggingface.co/v1/chat/completions"


def _error_prefix(lang: str) -> str:
    return ERROR_PREFIX.get(lang, ERROR_PREFIX["fr"])


def check_safety(user_input: str, lang: str = "fr") -> dict:
    lang = lang if lang in SAFETY else "fr"
    text = user_input.lower()

    for keyword in EMERGENCY_KEYWORDS:
        if keyword.lower() in text:
            return {
                "safe": False,
                "type": "emergency",
                "message": SAFETY[lang]["emergency"],
            }

    for keyword in DANGEROUS_KEYWORDS:
        if keyword.lower() in text:
            return {
                "safe": False,
                "type": "dangerous",
                "message": SAFETY[lang]["dangerous"],
            }

    return {"safe": True, "type": "safe", "message": ""}


def chat_completion(
    hf_token: str,
    messages: list,
    model: str = HF_MODEL,
    max_tokens: int = 600,
    lang: str = "fr",
) -> str:
    """Appel HuggingFace chat/completions (Llama)."""
    prefix = _error_prefix(lang)
    headers = {
        "Authorization": f"Bearer {hf_token}",
        "Content-Type": "application/json",
    }

    for attempt in range(5):
        response = requests.post(
            API_URL,
            headers=headers,
            json={
                "model": model,
                "messages": messages,
                "max_tokens": max_tokens,
                "temperature": 0.7,
                "stream": False,
            },
            timeout=120,
        )

        if response.status_code == 503 or len(response.text.strip()) == 0:
            time.sleep(20)
            continue

        try:
            result = response.json()
        except Exception:
            time.sleep(10)
            continue

        if "choices" in result:
            return result["choices"][0]["message"]["content"].strip()
        if "error" in result:
            err = str(result["error"])
            if "loading" in err.lower():
                time.sleep(20)
                continue
            return f"{prefix} {result['error']}"

    return f"{prefix} Echec apres 5 tentatives."


def _ask_hf(hf_token: str, messages: list, max_tokens: int = 400) -> str:
    return chat_completion(hf_token, messages, HF_MODEL, max_tokens, "en")


def enhanced_health_query(
    hf_token: str,
    user_question: str,
    lang: str = "fr",
) -> tuple[str, dict]:
    """Phase 2 RAG : OpenFDA + PubMed puis Llama."""
    from rag import build_enriched_prompt, fetch_rag_context

    safety = check_safety(user_question, lang)
    if not safety["safe"]:
        return safety["message"], {"blocked": True}

    ctx = fetch_rag_context(user_question)
    enriched = build_enriched_prompt(user_question, ctx["context_parts"])
    system_prompt = get_system_prompt(lang)

    answer = chat_completion(
        hf_token,
        [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": enriched},
        ],
        HF_MODEL,
        600,
        lang,
    )
    return answer, ctx


def test_connection(hf_token: str, lang: str = "fr") -> tuple[bool, str]:
    """Verify the HuggingFace token with a minimal API call."""
    lang = lang if lang in UI else "fr"
    texts = UI[lang]

    if not hf_token or not hf_token.strip():
        return False, texts["err_empty_token"]
    if not hf_token.strip().startswith("hf_"):
        return False, texts["err_token_format"]

    reply = _ask_hf(
        hf_token.strip(),
        [{"role": "user", "content": "Reply with exactly: OK"}],
        max_tokens=10,
    )
    prefix = _error_prefix(lang)
    if reply.startswith(ERROR_PREFIX["fr"]) or reply.startswith(ERROR_PREFIX["en"]) or reply.startswith(ERROR_PREFIX["ar"]):
        return False, reply
    return True, texts["ok_connected"]


class _FakeChoice:
    def __init__(self, text: str):
        self.message = type("msg", (), {"content": text})()


class _FakeResponse:
    def __init__(self, text: str):
        self.choices = [_FakeChoice(text)]


def _make_hf_client(hf_token: str):
    """OpenAI-compatible shim bound to one HuggingFace token."""
    token = hf_token.strip()

    class FakeClient:
        class chat:
            class completions:
                @staticmethod
                def create(model=None, messages=None, max_tokens=400, **kwargs):
                    return _FakeResponse(_ask_hf(token, messages or [], max_tokens))

    return FakeClient()


class HealthChatbot:
    def __init__(self, client, model: str, system_prompt: str, lang: str = "fr"):
        self.client = client
        self.model = model
        self.system_prompt = system_prompt
        self.lang = lang
        self.conversation_history: list[dict] = []

    def set_language(self, lang: str) -> None:
        self.lang = lang if lang in SAFETY else "fr"
        self.system_prompt = get_system_prompt(self.lang)

    def ask(self, user_input: str, verbose: bool = False) -> str:
        safety = check_safety(user_input, self.lang)
        if not safety["safe"]:
            return safety["message"]

        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history)
        messages.append({"role": "user", "content": user_input})

        prefix = _error_prefix(self.lang)
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=600,
            )
            bot_response = response.choices[0].message.content
        except Exception as e:
            bot_response = f"{prefix} API: {e}"

        self.conversation_history.append({"role": "user", "content": user_input})
        self.conversation_history.append({"role": "assistant", "content": bot_response})
        return bot_response

    def reset(self) -> None:
        self.conversation_history.clear()

    def load_history(self, messages: list[dict]) -> None:
        """Restore multi-turn memory from stored UI messages."""
        self.conversation_history = []
        for msg in messages:
            if msg["role"] in ("user", "assistant"):
                self.conversation_history.append(
                    {"role": msg["role"], "content": msg["content"]}
                )


def create_healthbot(hf_token: str, lang: str = "fr") -> HealthChatbot:
    lang = lang if lang in SAFETY else "fr"
    return HealthChatbot(
        _make_hf_client(hf_token),
        HF_MODEL,
        get_system_prompt(lang),
        lang,
    )
