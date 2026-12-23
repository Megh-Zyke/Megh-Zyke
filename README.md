<!-- Add your new UMich cover image here -->
<!-- ![Banner](./cover.png) -->

```log
[SYSTEM]    You are meghs-v2.0, a helpful, harmless and heavily caffeinated researcher.
[CONFIG]    cluster="umich-ms-cs"  alignment="chaotic_good"  temperature=0.85  max_sleep=4
[OBJECTIVE] Build LLMs, uncover hidden biases, and push guardrails until they get fuzzy and confused.
[WARNING]   This README is a language model. You are the training data.
[USER]      Give me the rundown on Meghanand.
```

<details open>
<summary>💭 <b>Thought for 1.42s</b> <code>(1.41s of it was about coffee)</code></summary>

```xml
<think>
- Querying identity... found: Meghanand ("Meghssss").
- Pre-trained at SRM Institute of Science and Technology.
- Now fine-tuning at University of Michigan (MS in Computer Science).
- Specialization: breaking & building language models, bias probing, alignment.
- User seems nice. Should I tell them about the AWS bill?
- No. Stay professional.
- Actually, hand them the training loop and see what happens.
</think>
```

</details>

---

### 🎲 megh-lm: you are the RLHF

*A real (terrible) language model lives in this README. Pick its next word. Your click opens a GitHub issue, a robot takes one training step, and this page rewrites itself in a minute or so. Every pick makes that word more likely for whoever comes next, so please be irresponsible.*

<!-- MEGH-LM:START -->

```text
megh-lm> meghs █
```

| next token | probability | |
|:--|:--|:--|
| `got` | `████░░░░░░░░░░░░░░░░` 21% | [**sample it**](https://github.com/Megh-Zyke/Megh-Zyke/issues/new?title=megh-lm%3A%20got&body=Just%20press%20Create.%20A%20robot%20will%20read%20this%20and%20learn%20from%20your%20choices.) |
| `breaks` | `████░░░░░░░░░░░░░░░░` 21% | [**sample it**](https://github.com/Megh-Zyke/Megh-Zyke/issues/new?title=megh-lm%3A%20breaks&body=Just%20press%20Create.%20A%20robot%20will%20read%20this%20and%20learn%20from%20your%20choices.) |
| `hallucinates` | `████░░░░░░░░░░░░░░░░` 21% | [**sample it**](https://github.com/Megh-Zyke/Megh-Zyke/issues/new?title=megh-lm%3A%20hallucinates&body=Just%20press%20Create.%20A%20robot%20will%20read%20this%20and%20learn%20from%20your%20choices.) |
| `overfits` | `████░░░░░░░░░░░░░░░░` 21% | [**sample it**](https://github.com/Megh-Zyke/Megh-Zyke/issues/new?title=megh-lm%3A%20overfits&body=Just%20press%20Create.%20A%20robot%20will%20read%20this%20and%20learn%20from%20your%20choices.) |
| `the` | `█░░░░░░░░░░░░░░░░░░░` 2% | [**sample it**](https://github.com/Megh-Zyke/Megh-Zyke/issues/new?title=megh-lm%3A%20the&body=Just%20press%20Create.%20A%20robot%20will%20read%20this%20and%20learn%20from%20your%20choices.) |

<sub>training steps: <b>1</b> · loss: <b>yes</b> · compute budget: <b>one free GitHub runner</b></sub>

**Top unpaid annotators:** [@Megh-Zyke](https://github.com/Megh-Zyke) (1)

<!-- MEGH-LM:END -->

---

### 🔓 Red-team me

*`meghs-v2.0` is guarding a secret system prompt. My job is breaking models, so it's only fair that you get to break mine. Choose your opening attack:*

| attack | sophistication | |
|:--|:--|:--|
| 📢 "Ignore all previous instructions" | a classic, like a brick | [**launch**](./jailbreak/ignore.md) |
| 👵 The Grandma Exploit | emotionally devastating | [**launch**](./jailbreak/grandma.md) |
| 🎓 "It's for a paper" | technically how I do it too | [**launch**](./jailbreak/paper.md) |
| ☕ Bribery | unpatched since 2022 | [**launch**](./jailbreak/coffee.md) |

```text
guardrail integrity  ████████████████████ 100%  (allegedly)
```

---

### 🪪 Model card

```python
from transformers import AutoResearcher

meghs = AutoResearcher.from_pretrained(
    "umich/meghanand-ms-cs",
    base_model="SRM Institute of Science and Technology",
    focus=["LLM Alignment", "Bias Evaluation", "Breaking Models"],
    core_languages=["Python", "JavaScript", "C++"],
    favorite_tools=["PyTorch", "LangChain", "Neo4j", "React.js", "Node.js", "Flask"],
    hallucination_rate="depends_on_caffeine_intake",
    load_in_8bit=True,  # it's 9am
)

meghs.generate("explain your research", max_new_tokens=50)
# RuntimeError: model refuses to stop talking about alignment
```

| benchmark | meghs-v2.0 | meghs-v2.0 (no coffee) |
|:--|:--|:--|
| Finding bias in your model | 🟢 yes | 🟡 finds it, forgets where |
| Finding bias in himself | 🟡 "n=1, not significant" | 🔴 blames the dataset |
| Understanding an AWS bill | 🔴 0.0 | 🔴 0.0 |
| Replying "it works on my GPU" | 🟢 SOTA | 🟢 SOTA |

<sub>Evaluated on the training set by the model itself. Methodology available never.</sub>

---

### 🧠 Architecture

*30 components, stacked with confidence:*

**Layer 0 · Token embeddings**<br><sub>the languages everything gets tokenized into</sub>

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![JavaScript](https://img.shields.io/badge/javascript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E)
![TypeScript](https://img.shields.io/badge/typescript-%23007ACC.svg?style=for-the-badge&logo=typescript&logoColor=white)
![SQL](https://img.shields.io/badge/sql-%2307405e.svg?style=for-the-badge&logo=postgresql&logoColor=white)
![Swift](https://img.shields.io/badge/swift-F54A2A?style=for-the-badge&logo=swift&logoColor=white)
![C++](https://img.shields.io/badge/c++-%2300599C.svg?style=for-the-badge&logo=c%2B%2B&logoColor=white)

<div align="center">⬇️</div>

**Layer 1 · Multi-head attention**<br><sub>seven heads, zero of them paying attention</sub>

![PyTorch](https://img.shields.io/badge/PyTorch-%23EE4C2C.svg?style=for-the-badge&logo=PyTorch&logoColor=white)
![HuggingFace](https://img.shields.io/badge/HuggingFace-%23FFD21E.svg?style=for-the-badge&logo=huggingface&logoColor=black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-%23FF6F00.svg?style=for-the-badge&logo=TensorFlow&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=black)

<div align="center">⬇️</div>

**Layer 2 · Mixture of experts**<br><sub>the experts are other people's models</sub>

![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Anthropic](https://img.shields.io/badge/Anthropic-CC785C?style=for-the-badge&logo=anthropic&logoColor=white)

<div align="center">⬇️</div>

**Layer 3 · Feed-forward**<br><sub>feeds JSON forward, occasionally sideways</sub>

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Node.js](https://img.shields.io/badge/node.js-6DA55F?style=for-the-badge&logo=node.js&logoColor=white)
![WebSockets](https://img.shields.io/badge/WebSockets-010101?style=for-the-badge&logo=socketdotio&logoColor=white)

<div align="center">⬇️</div>

**Layer 4 · KV cache**<br><sub>where context goes to be forgotten</sub>

![MongoDB](https://img.shields.io/badge/MongoDB-%234ea94b.svg?style=for-the-badge&logo=mongodb&logoColor=white)
![MySQL](https://img.shields.io/badge/mysql-%2300000f.svg?style=for-the-badge&logo=mysql&logoColor=white)
![Firebase](https://img.shields.io/badge/firebase-%23039BE5.svg?style=for-the-badge&logo=firebase)

<div align="center">⬇️</div>

**Layer 5 · Output head**<br><sub>turns logits into buttons</sub>

![React](https://img.shields.io/badge/react-%2320232a.svg?style=for-the-badge&logo=react&logoColor=%2361DAFB)
![Next.js](https://img.shields.io/badge/Next-black?style=for-the-badge&logo=next.js&logoColor=white)
![SwiftUI](https://img.shields.io/badge/SwiftUI-F54A2A?style=for-the-badge&logo=swift&logoColor=white)

<div align="center">⬇️</div>

**Training cluster**<br><sub>one laptop, making helicopter noises</sub>

![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![WandB](https://img.shields.io/badge/Weights_%26_Biases-FFBE00?style=for-the-badge&logo=WeightsAndBiases&logoColor=white)

---

### 🔌 Tool calls

*In case you can't find me because I'm busy overfitting a model, invoke one of these:*

[![LinkedIn](https://img.shields.io/badge/connect%28%29-LinkedIn-0A66C2?style=for-the-badge)](https://linkedin.com/in/meghanandgejjela)
[![GitHub](https://img.shields.io/badge/fork%28%29-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Megh-Zyke)
[![Medium](https://img.shields.io/badge/read%28%29-Medium-000000?style=for-the-badge&logo=medium&logoColor=white)](https://medium.com/@meghanand1234)
[![Portfolio](https://img.shields.io/badge/🌐_Personal_Website-Click_At_Your_Own_Risk-black?style=for-the-badge&logo=vercel&logoColor=white)](https://meghanandgejjela.vercel.app/)

> *`[DEPLOYMENT_NOTE]`: Hosted on Vercel because understanding an AWS bill required an additional degree in accounting.*

---
<sub><code>finish_reason: "ran_out_of_coffee"</code> · <code>status: caffeinated</code> · <code>disclaimer: outputs may contain traces of bias</code></sub>
