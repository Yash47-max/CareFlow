"""Small client for the local Ollama API. Standard library only; talks to this laptop only."""
import json
import re
import urllib.request

BASE_URL = "http://127.0.0.1:11434"
MODEL = "llama3.2:1b"
# Ignore system proxy settings so that local requests stay local
_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def status():
    """Return (ready, message). A quick check that does not load the model."""
    try:
        with _opener.open(f"{BASE_URL}/api/tags", timeout=3) as response:
            names = [m["name"] for m in json.load(response)["models"]]
    except Exception:
        return False, "Ollama is not running. Verified rule-based answers will be used."
    if MODEL not in names:
        return False, f"Ollama is running, but {MODEL} was not found. Check OLLAMA_MODELS."
    return True, f"Local model {MODEL} is available."


def _numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?", text.replace(",", "")))


# Words that signal a cause or benefit; rejected unless the facts themselves use them
CLAIMS = r"because|due to|caus|leads? to|results? in|insufficient|shortage|understaff|improv|more patients"


def explain(question, facts, audience="hospital staff"):
    """Reword verified facts. Raises an error if the reply cannot be trusted."""
    prompt = (f"You explain hospital operations results to a {audience} in simple English, in at most 4 sentences. "
              "Use ONLY the facts. Do not add numbers, causes or medical advice. "
              "Keep words such as forecast and simulated.\n"
              f"Facts: {facts}\nQuestion: {question}")
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False, "keep_alive": "2m",
                       "options": {"temperature": 0, "num_ctx": 1024, "num_predict": 180}}).encode()
    request = urllib.request.Request(f"{BASE_URL}/api/generate", body,
                                     {"Content-Type": "application/json"})
    with _opener.open(request, timeout=120) as response:
        reply = json.load(response)["response"].strip()
    if not reply or not _numbers(reply) <= _numbers(facts):
        raise ValueError("the model added or changed a number")
    if set(re.findall(CLAIMS, reply.lower())) - set(re.findall(CLAIMS, facts.lower())):
        raise ValueError("the model made an unsupported claim")
    # Drop repeated sentences
    return " ".join(dict.fromkeys(re.split(r"(?<=[.!?])\s+", reply)))
