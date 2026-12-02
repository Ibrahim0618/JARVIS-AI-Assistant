
import json
import urllib.request

from intent_classifier import classify_token_complexity
from config import MODEL, API_URL


def get_dynamic_token_limit(chat_messages):

    last_message = chat_messages[-1]["content"]

    complexity = classify_token_complexity(last_message)

    token_limits = {
        "NORMAL": 256,
        "FOLLOW_UP": 384,
        "DETAILED": 512,
        "COMPLEX": 768
    }

    token_limit = token_limits.get(complexity, 256)

    print("\n[DYNAMIC TOKEN ALLOCATION]")
    print(f"Complexity: {complexity}")
    print(f"Allocated tokens: {token_limit}")

    return token_limit


def ask_ollama(chat_messages):

    token_limit = get_dynamic_token_limit(chat_messages)

    working_messages = list(chat_messages)
    full_response = ""

    max_continuations = 2
    continuation_count = 0

    total_duration = 0
    load_duration = 0
    prompt_duration = 0
    generation_duration = 0

    prompt_tokens = 0
    generated_tokens = 0

    while True:

        payload = {
            "model": MODEL,
            "messages": working_messages,
            "stream": False,
            "options": {
                "num_predict": token_limit
            }
        }

        data = json.dumps(payload).encode("utf-8")

        request = urllib.request.Request(
            API_URL,
            data=data,
            headers={"Content-Type": "application/json"}
        )

        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        response_text = result["message"]["content"].strip()

        full_response += (
            "\n" + response_text if full_response else response_text
        )

        total_duration += result.get("total_duration", 0)
        load_duration += result.get("load_duration", 0)
        prompt_duration += result.get("prompt_eval_duration", 0)
        generation_duration += result.get("eval_duration", 0)

        prompt_tokens += result.get("prompt_eval_count", 0)
        generated_tokens += result.get("eval_count", 0)

        done_reason = result.get("done_reason")

        print(f"\n[GENERATION] Chunk: {continuation_count + 1}")
        print(f"Generated tokens: {result.get('eval_count', 0)}")
        print(f"Done reason: {done_reason}")

        # Continue only when Ollama confirms token-limit stopping
        if done_reason != "length":
            break

        if continuation_count >= max_continuations:
            print("[JARVIS] Continuation limit reached.")
            break

        continuation_count += 1

        working_messages.append({
            "role": "assistant",
            "content": response_text
        })

        working_messages.append({
    "role": "user",
    "content": (
        "Continue from the exact point where your previous response "
        "ended. Do not repeat any completed sentence, heading, "
        "paragraph, list item, or example. If the previous response "
        "ends with an incomplete sentence, finish that sentence first. "
        "Continue only with the remaining content."
    )
})

        print("[JARVIS] Continuing incomplete response...")

    # Performance metrics

    total_duration /= 1e9
    load_duration /= 1e9
    prompt_duration /= 1e9
    generation_duration /= 1e9

    tokens_per_second = (
        generated_tokens / generation_duration
        if generation_duration > 0 else 0
    )

    print("\n[OLLAMA PERFORMANCE]")
    print(f"Initial token allocation: {token_limit}")
    print(f"Continuations: {continuation_count}")
    print(f"Total generated tokens: {generated_tokens}")
    print(f"Model load time: {load_duration:.2f} seconds")
    print(f"Prompt processing: {prompt_duration:.2f} seconds")
    print(f"Token generation: {generation_duration:.2f} seconds")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Generation speed: {tokens_per_second:.2f} tokens/sec")
    print(f"Ollama total time: {total_duration:.2f} seconds\n")

    return full_response


def classify_intent(query):

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": """
You are JARVIS Intent Classifier.

Classify the user's question into exactly one category:

LOCAL:
- Personal questions about the user.
- Questions about previous conversations.
- Memory and preferences.
- Normal conversation and greetings.
- Explanations, tutorials and general knowledge.
- Programming and technical help.
- Questions about the user's projects and progress.

WEB:
- Latest or current information.
- Breaking news and recent events.
- Current prices, stock markets and exchange rates.
- Live weather and forecasts.
- Current political positions and office holders.
- Sports live scores and current results.
- Information that requires up-to-date internet sources.

Rules:
- Understand English and Tanglish.
- Focus on the actual meaning, not individual keywords.
- Personal questions must always be LOCAL.
- If the question explicitly asks for latest or current information, choose WEB.
- If unsure, choose LOCAL.

Reply with exactly one word:
LOCAL or WEB.
"""
            },
            {
                "role": "user",
                "content": query
            }
        ],
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={"Content-Type": "application/json"}
    )

    try:

        with urllib.request.urlopen(request, timeout=10) as response:
            result = json.loads(response.read().decode("utf-8"))

        total_duration = result.get("total_duration", 0) / 1e9
        load_duration = result.get("load_duration", 0) / 1e9
        prompt_duration = result.get("prompt_eval_duration", 0) / 1e9
        generation_duration = result.get("eval_duration", 0) / 1e9

        generated_tokens = result.get("eval_count", 0)

        tokens_per_second = (
            generated_tokens / generation_duration
            if generation_duration > 0 else 0
        )

        print("\n[INTENT PERFORMANCE]")
        print(f"Model load time: {load_duration:.2f} seconds")
        print(f"Prompt processing: {prompt_duration:.2f} seconds")
        print(f"Token generation: {generation_duration:.2f} seconds")
        print(f"Generated tokens: {generated_tokens}")
        print(f"Generation speed: {tokens_per_second:.2f} tokens/sec")
        print(f"Intent total time: {total_duration:.2f} seconds\n")

        intent = result["message"]["content"].strip().upper()

        if "WEB" in intent:
            return "WEB"

        return "LOCAL"

    except Exception:
        return "LOCAL"
