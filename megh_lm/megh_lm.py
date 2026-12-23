"""megh-lm: a bigram language model that GitHub visitors fine-tune one click at a time.

  python megh_lm.py render                          redraw the README section
  python megh_lm.py apply issues.json results.json  apply visitor clicks, then redraw
  python megh_lm.py close results.json              reply to and close handled issues

To change what it says, edit corpus.txt (one sentence per line).
Visitors can only pick words from that file, so nobody can put their own text on the README.
"""
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
README = HERE.parent / "README.md"
STATE = HERE / "state.json"
REPO = "Megh-Zyke/Megh-Zyke"
PREFIX = "megh-lm: "
BOS, EOS = "<bos>", "<eos>"
JAILBREAK = "i-jailbroke-meghs"
TOP_K, MIN_LEN, MAX_LEN, HISTORY = 5, 4, 20, 5
START, END = "<!-- MEGH-LM:START -->", "<!-- MEGH-LM:END -->"


def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"context": [], "rewards": {}, "outputs": [], "annotators": {},
            "jailbreakers": [], "steps": 0}


def top_k(state):
    """Next-token probabilities: corpus bigrams + visitor rewards + a pinch of chaos."""
    bigrams, unigrams = defaultdict(Counter), Counter()
    for line in (HERE / "corpus.txt").read_text().splitlines():
        words = line.split()
        if words:
            for a, b in zip([BOS] + words, words + [EOS]):
                bigrams[a][b] += 1
                unigrams[b] += 1
    context = state["context"]
    if len(context) >= MAX_LEN:
        return [(EOS, 1.0)]
    prev = context[-1] if context else BOS
    counts = bigrams[prev] + Counter(state["rewards"].get(prev, {}))
    n, total = sum(counts.values()), sum(unigrams.values())
    scores = {}
    for word in unigrams:
        if word == prev or (word == EOS and len(context) < MIN_LEN):
            continue
        seen = counts[word] / n if n else 0
        scores[word] = 0.85 * seen + 0.15 * unigrams[word] / total
    mass = sum(scores.values())
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))[:TOP_K]
    return [(word, score / mass) for word, score in ranked]


def issue_link(token):
    title = quote(PREFIX + token, safe="")
    body = quote("Just press Create. A robot will read this and learn from your choices.", safe="")
    return f"https://github.com/{REPO}/issues/new?title={title}&body={body}"


def user(login):
    return f"[@{login}](https://github.com/{login})"


def render(state):
    out = [START, "", "```text",
           "megh-lm> " + " ".join(state["context"] + ["█"]), "```", "",
           "| next token | probability | |", "|:--|:--|:--|"]
    for word, p in top_k(state):
        bar = "█" * max(1, round(p * 20))
        out.append(f"| `{word}` | `{bar.ljust(20, '░')}` {p:.0%} | [**sample it**]({issue_link(word)}) |")
    out += ["", f"<sub>training steps: <b>{state['steps']}</b> · loss: <b>yes</b> · "
                "compute budget: <b>one free GitHub runner</b></sub>", ""]
    if state["outputs"]:
        out += ["**Recent generations** (peer reviewed by nobody)", ""]
        out += [f"- “{o['text']}” · ended by {user(o['by'])}" for o in state["outputs"]] + [""]
    if state["annotators"]:
        best = sorted(state["annotators"].items(), key=lambda kv: (-kv[1], kv[0]))[:5]
        out += ["**Top unpaid annotators:** " + " · ".join(f"{user(u)} ({n})" for u, n in best), ""]
    if state["jailbreakers"]:
        out += ["**Guardrail incident log:** " + " · ".join(map(user, state["jailbreakers"])), ""]
    out.append(END)
    text = README.read_text()
    if text.count(START) != 1 or text.count(END) != 1:
        sys.exit("README.md must contain the MEGH-LM START and END markers exactly once")
    head, rest = text.split(START)
    README.write_text(head + "\n".join(out) + rest.split(END)[1])


def apply_token(state, token, login):
    """Apply one visitor click and return the reply to post."""
    if token == JAILBREAK:
        others = [u for u in state["jailbreakers"] if u != login]
        state["jailbreakers"] = [login] + others[:9]
        return "🚨 Incident logged. Your name is now on the README. The guardrails are in therapy."
    if token not in [word for word, _ in top_k(state)]:
        return ("🫠 That token fell out of the top-k, probably because someone sampled before you. "
                "Refresh the profile and pick a new one.")
    prev = state["context"][-1] if state["context"] else BOS
    row = state["rewards"].setdefault(prev, {})
    row[token] = row.get(token, 0) + 1
    state["steps"] += 1
    state["annotators"][login] = state["annotators"].get(login, 0) + 1
    if token == EOS:
        text = " ".join(state["context"])
        state["outputs"] = [{"text": text, "by": login}] + state["outputs"][:HISTORY - 1]
        state["context"] = []
        return f"🛑 `finish_reason: \"stop\"`. You ended it at:\n\n> {text}\n\nBold. A new generation has started."
    state["context"].append(token)
    return (f"✅ Sampled `{token}`. The weights have been updated and it is your fault.\n\n"
            f"> {' '.join(state['context'])} █")


def main():
    mode = sys.argv[1]
    if mode == "close":
        for r in json.loads(Path(sys.argv[2]).read_text()):
            subprocess.run(["gh", "issue", "close", str(r["number"]), "--comment", r["reply"]], check=True)
        return
    state = load_state()
    if mode == "apply":
        results = []
        for issue in sorted(json.loads(Path(sys.argv[2]).read_text()), key=lambda i: i["number"]):
            login = (issue.get("author") or {}).get("login", "")
            if issue["title"].startswith(PREFIX) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}", login):
                token = issue["title"][len(PREFIX):].strip()
                results.append({"number": issue["number"], "reply": apply_token(state, token, login)})
        Path(sys.argv[3]).write_text(json.dumps(results))
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    render(state)


if __name__ == "__main__":
    main()
