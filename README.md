<p align="center">
  <img src="assets/portfolio/hello.svg" width="100%" alt="Hi, I’m Rahul 👋" />
</p>

<h3 align="center">I build search tools and fix bugs in scientific Python.</h3>

<p align="center">
  <a href="https://www.linkedin.com/in/rahul-adya/"><img height="30" src="assets/portfolio/connect.svg" alt="LinkedIn"></a>&nbsp;
  <a href="https://github.com/search?q=author%3ARahulAdyaa+is%3Apr+is%3Apublic+-user%3ARahulAdyaa&amp;type=pullrequests"><img height="30" src="assets/portfolio/pulls.svg" alt="Pull requests"></a>&nbsp;
  <a href="activity/README.md"><img height="30" src="assets/portfolio/activity.svg" alt="Activity log"></a>
</p>

<p align="center">
  <img src="assets/portfolio/intro.svg" width="540" alt="Scientific Python, HomeAtlas and Punjabi NLP" />
</p>

---

## 👋 About me

I’m **Rahul Adya**, a 2026 graduate of **Thapar Institute of Engineering and Technology**.

I can usually remember what a document says long after I’ve forgotten its filename. That’s why I built [HomeAtlas](https://github.com/RahulAdyaa/HomeAtlas). I also train models to recognise sentiment in Punjabi news.

At Thapar, I co-invented a [smart mirror that syncs with a smartwatch](#-patent-application). I contribute to [QuTiP](https://github.com/qutip/qutip/pull/3138), [aeon](https://github.com/aeon-toolkit/aeon/pull/4159) and [hls4ml](https://github.com/fastmachinelearning/hls4ml/pull/1663).

## 🔎 A few numbers

<table>
<tr>
<td width="33%" align="center" valign="top"><h3>119 / 121</h3><sub>HomeAtlas queries with a relevant result in the top five</sub></td>
<td width="34%" align="center" valign="top"><h3>3,899</h3><sub>Punjabi news articles in the sentiment analysis dataset</sub></td>
<td width="33%" align="center" valign="top"><h3>771 → 4.7 ms</h3><sub>Time to swap two qubits in one QuTiP benchmark</sub></td>
</tr>
</table>

## 🏠 Featured project · [HomeAtlas](https://github.com/RahulAdyaa/HomeAtlas)

<a href="https://github.com/RahulAdyaa/HomeAtlas"><img src="assets/portfolio/homeatlas.svg" width="100%" alt="Example search for a warranty card. The saved location is the top drawer of the study desk."></a>

A PDF can tell you when a warranty expires. It can’t tell you which drawer holds the original card. **HomeAtlas** connects the two. Save a document with its location, then search in your own words to open the source or find it on a 3D floor plan.

> Try asking *“Aadhaar kahan hai?”* even if the record is in English.

On [121 synthetic questions](https://github.com/RahulAdyaa/HomeAtlas/blob/main/evaluation/RAG_EVALUATION_REPORT.md#L20-L24), HomeAtlas found a relevant source in the first five results **98.35%** of the time.

<details>
<summary><b>See the app, search pipeline and evaluation</b></summary>

[![HomeAtlas 3D room editor with fictional household records](assets/portfolio/rooms.png)](https://github.com/RahulAdyaa/HomeAtlas)

- **Search.** BM25 matches keywords, multilingual E5 finds related phrases, and SigLIP2 matches visual details.
- **Answer.** Qwen3-VL uses the retrieved evidence and links back to the original file. The app can decline to answer when the evidence is too weak.
- **Language.** On [38 questions with typos or Hinglish](https://github.com/RahulAdyaa/HomeAtlas/blob/main/evaluation/RAG_EVALUATION_REPORT.md#L26-L33), the mean reciprocal rank at five was **0.966**.
- **Source checks.** A [separate automated review](https://github.com/RahulAdyaa/HomeAtlas/blob/main/evaluation/RAG_EVALUATION_REPORT.md#L146-L155) marked **35 of 36** substantive answers faithful to their sources.

</details>

## 🛠 Other projects

| Project | What it does | Result |
| --- | --- | --- |
| [**Punjabi News Sentiment**](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis) | Detects sentiment in Punjabi headlines. | **75% accuracy** with fine-tuned L3Cube Punjabi-BERT |
| [**KnowBase**](https://github.com/RahulAdyaa/KnowBase) | Shows sources before streaming an answer. | [**8/8** test queries](https://github.com/RahulAdyaa/KnowBase/blob/main/README.md#L320-L326) found the right document in [**49 ms** median](https://github.com/RahulAdyaa/KnowBase/blob/main/README.md#L375) |
| [**TaskForge**](https://github.com/RahulAdyaa/taskforge) | Splits a goal into tasks based on team capacity. | **Under 3 s** to draft, **under 100 ms** to sync edits |
| [**TerraNode**](https://github.com/RahulAdyaa/TerraNode) | Puts weather radar and flights on the same 3D globe. | [**30+** data layers](https://github.com/RahulAdyaa/TerraNode/blob/main/README.md#L13) |
| [**Retriv**](https://github.com/RahulAdyaa/Retriv) | Searches PDFs by meaning. | [Hybrid ranking](https://github.com/RahulAdyaa/Retriv/blob/main/research-rag/backend/app/services/retriever.py#L75-L99) |

<details>
<summary><b>Inside the Punjabi dataset and Retriv</b></summary>

[![Punjabi corpus of 2,058 neutral, 1,186 negative and 655 positive articles](assets/portfolio/punjabi.svg)](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis/blob/main/Labelled%20Dataset.csv)

In the [labelled dataset](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis/blob/main/Labelled%20Dataset.csv), neutral stories outnumbered positive ones by three to one. I used class weights during training. Punjabi-BERT outperformed the multilingual baselines.

[![Retriv combines keyword and semantic search, then reranks the matches](assets/portfolio/retriv.svg)](https://github.com/RahulAdyaa/Retriv)

Retriv uses a cross-encoder to score each passage against the question. [Read the retrieval code](https://github.com/RahulAdyaa/Retriv/blob/main/research-rag/backend/app/services/retriever.py#L75-L99)

</details>

## 🧪 How I work

In [QuTiP #3170](https://github.com/qutip/qutip/pull/3170), I wanted to swap two qubits without copying millions of zeros. Here’s how I tested the idea.

<table>
<tr>
<td width="33%" valign="top"><b>1. Trace the cost</b><br><sub>The swap expanded a sparse matrix into a full array.</sub></td>
<td width="34%" valign="top"><b>2. Change one thing</b><br><sub>Move only the stored entries and check the result against NumPy.</sub></td>
<td width="33%" valign="top"><b>3. Test the trade-off</b><br><sub>Time both sparse and fully populated matrices.</sub></td>
</tr>
</table>

<details>
<summary><b>Where the proposed change helped and where it hurt</b></summary>

On an 8,192-dimensional Heisenberg chain, the swap went from **771 ms to 4.7 ms** (best of five runs). On a fully populated 1,024 × 1,024 matrix in the same sparse format, sorting the entries pushed one swap from **19 ms to 41 ms**. [Benchmark and code](https://github.com/qutip/qutip/pull/3170)

</details>

## 🌍 Open source

<!-- upstream:start -->
<a href="activity/README.md"><img src="activity/upstream.svg" width="100%" alt="My pull requests to other projects. 30 pull requests, 5 merged, 20 open, 15 projects." /></a>

| Project | What I changed | Status |
| --- | --- | --- |
| **hls4ml** | Fixed the output shape of PyTorch `einsum` layers. [#1663](https://github.com/fastmachinelearning/hls4ml/pull/1663) · [test](https://github.com/fastmachinelearning/hls4ml/blob/8fd21151f8a77f590e7ad2c1cb67b67bd09e294a/test/pytest/test_pytorch_api.py#L1095-L1141) | 1&nbsp;merged |
| **Prometheus Operator** | Kept unsupported flags out of Rocket.Chat alert configs. [#9081](https://github.com/prometheus-operator/prometheus-operator/pull/9081) · [test](https://github.com/prometheus-operator/prometheus-operator/blob/a6f982ebd379d54ce99c968153b823a2c7c2c794/pkg/alertmanager/amcfg_test.go#L5600-L5618) | 1&nbsp;merged<br>3&nbsp;open |
| **aeon** | Isolated the RehabPile test files. [#4158](https://github.com/aeon-toolkit/aeon/pull/4158) · [test](https://github.com/aeon-toolkit/aeon/blob/2c5e135ac0be0f8db5dedbfc92c477f77d5950aa/aeon/datasets/tests/test_rehabpile_loader.py#L98-L112)<br>Stopped training time limits from leaking into later runs. [#4159](https://github.com/aeon-toolkit/aeon/pull/4159) · [test](https://github.com/aeon-toolkit/aeon/blob/bde2d3bc189cde284d4c4a1db6595d90a65892ee/aeon/classification/hybrid/tests/test_hc.py#L145) | 2&nbsp;merged<br>7&nbsp;open |
| **QuTiP** | Fixed an MPI startup crash after importing `loky`. [#3138](https://github.com/qutip/qutip/pull/3138) · [test](https://github.com/qutip/qutip/blob/d9f94e80021cd5f2469e2eff6c6de30354c99ada/tests/solver/test_parallel.py#L227-L254) | 1&nbsp;merged<br>1&nbsp;open |

<details>
<summary><b>20 open pull requests</b> grouped by project</summary>

| Project | Pull requests |
| --- | --- |
| [aeon-toolkit/aeon](https://github.com/aeon-toolkit/aeon) | [#4171](https://github.com/aeon-toolkit/aeon/pull/4171) · [#4170](https://github.com/aeon-toolkit/aeon/pull/4170) · [#4169](https://github.com/aeon-toolkit/aeon/pull/4169) · [#4165](https://github.com/aeon-toolkit/aeon/pull/4165) · [#4164](https://github.com/aeon-toolkit/aeon/pull/4164) · [#4160](https://github.com/aeon-toolkit/aeon/pull/4160) · [#4157](https://github.com/aeon-toolkit/aeon/pull/4157) |
| [prometheus-operator/prometheus-operator](https://github.com/prometheus-operator/prometheus-operator) | [#9102](https://github.com/prometheus-operator/prometheus-operator/pull/9102) · [#9092](https://github.com/prometheus-operator/prometheus-operator/pull/9092) · [#9089](https://github.com/prometheus-operator/prometheus-operator/pull/9089) |
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | [#6247](https://github.com/pybamm-team/PyBaMM/pull/6247) · [#6232](https://github.com/pybamm-team/PyBaMM/pull/6232) · [#6194](https://github.com/pybamm-team/PyBaMM/pull/6194) |
| [apache/parquet-java](https://github.com/apache/parquet-java) | [#4031](https://github.com/apache/parquet-java/pull/4031) |
| [kubeflow/spark-operator](https://github.com/kubeflow/spark-operator) | [#3383](https://github.com/kubeflow/spark-operator/pull/3383) |
| [mlpack/mlpack](https://github.com/mlpack/mlpack) | [#4292](https://github.com/mlpack/mlpack/pull/4292) |
| [mne-tools/mne-python](https://github.com/mne-tools/mne-python) | [#14681](https://github.com/mne-tools/mne-python/pull/14681) |
| [qutip/qutip](https://github.com/qutip/qutip) | [#3170](https://github.com/qutip/qutip/pull/3170) |
| [scikit-hep/awkward](https://github.com/scikit-hep/awkward) | [#4652](https://github.com/scikit-hep/awkward/pull/4652) |
| [scikit-learn-contrib/MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | [#1070](https://github.com/scikit-learn-contrib/MAPIE/pull/1070) |

</details>

[All pull requests and outcomes](activity/README.md#pull-requests-to-other-projects)
<!-- upstream:end -->

## 💡 Patent application

<a href="https://search.ipindia.gov.in/IPOJournal/Journal/ViewJournal?FileName=ipo-docs%5cIPIndia_Docs%5cPAT%5c2025%5c41_2025%5cOfficial+Journal+%2841-2025%29+10.10.2025%29+1st+part.pdf#page=176"><img src="assets/portfolio/mirror.svg" width="100%" alt="A Multimodal Health Monitoring System via Smart Mirror and Wearable Synchronization. Indian patent application 202511089243 A."></a>

I’m a **co-inventor** of a health monitoring system developed at **Thapar Institute of Engineering and Technology**. A smartwatch sends health and activity readings wirelessly to a smart mirror, where you can see them alongside your reflection.

**Filed** 18 September 2025 · **Published** 10 October 2025 · [Indian Patent Office Journal, 202511089243 A](https://search.ipindia.gov.in/IPOJournal/Journal/ViewJournal?FileName=ipo-docs%5cIPIndia_Docs%5cPAT%5c2025%5c41_2025%5cOfficial+Journal+%2841-2025%29+10.10.2025%29+1st+part.pdf#page=176)

## Tech stack

<p>
  <img src="assets/portfolio/python.svg" width="152" alt="Python">
  <img src="assets/portfolio/pytorch.svg" width="152" alt="PyTorch">
  <img src="assets/portfolio/fastapi.svg" width="152" alt="FastAPI">
  <img src="assets/portfolio/postgresql.svg" width="152" alt="PostgreSQL">
  <img src="assets/portfolio/react.svg" width="152" alt="React">
</p>

<details>
<summary><b>All 30 skills by area</b></summary>

### AI & Machine Learning

<p>
  <img src="assets/portfolio/python.svg" width="152" alt="Python">
  <img src="assets/portfolio/pytorch.svg" width="152" alt="PyTorch">
  <img src="assets/portfolio/huggingface.svg" width="152" alt="Hugging Face">
  <img src="assets/portfolio/scikitlearn.svg" width="152" alt="scikit-learn">
  <img src="assets/portfolio/numpy.svg" width="152" alt="NumPy">
  <img src="assets/portfolio/nlp.svg" width="152" alt="NLP">
  <img src="assets/portfolio/rag.svg" width="152" alt="Multimodal RAG">
  <img src="assets/portfolio/hybrid.svg" width="152" alt="Hybrid search">
  <img src="assets/portfolio/fine.svg" width="152" alt="LLM fine-tuning">
  <img src="assets/portfolio/ragas.svg" width="152" alt="Ragas">
</p>

### Systems & Backend

<p>
  <img src="assets/portfolio/cplusplus.svg" width="152" alt="C++">
  <img src="assets/portfolio/fastapi.svg" width="152" alt="FastAPI">
  <img src="assets/portfolio/django.svg" width="152" alt="Django">
  <img src="assets/portfolio/nodedotjs.svg" width="152" alt="Node.js">
  <img src="assets/portfolio/express.svg" width="152" alt="Express">
  <img src="assets/portfolio/redis.svg" width="152" alt="Redis">
  <img src="assets/portfolio/docker.svg" width="152" alt="Docker">
  <img src="assets/portfolio/git.svg" width="152" alt="Git">
  <img src="assets/portfolio/postman.svg" width="152" alt="Postman">
  <img src="assets/portfolio/api.svg" width="152" alt="REST APIs">
</p>

### Product & Data

<p>
  <img src="assets/portfolio/react.svg" width="152" alt="React">
  <img src="assets/portfolio/nextdotjs.svg" width="152" alt="Next.js">
  <img src="assets/portfolio/typescript.svg" width="152" alt="TypeScript">
  <img src="assets/portfolio/javascript.svg" width="152" alt="JavaScript">
  <img src="assets/portfolio/threedotjs.svg" width="152" alt="Three.js">
  <img src="assets/portfolio/postgresql.svg" width="152" alt="PostgreSQL">
  <img src="assets/portfolio/sql.svg" width="152" alt="SQL">
  <img src="assets/portfolio/mongodb.svg" width="152" alt="MongoDB">
  <img src="assets/portfolio/pgvector.svg" width="152" alt="pgvector">
  <img src="assets/portfolio/chroma.svg" width="152" alt="ChromaDB">
</p>

</details>

<details>
<summary><b>Languages in my projects</b></summary>

<!-- languages:start -->
| Project | Top languages by file size |
| --- | --- |
| [HomeAtlas](https://github.com/RahulAdyaa/HomeAtlas) | Python&nbsp;54% · TypeScript&nbsp;33% · JavaScript&nbsp;10% |
| [Punjabi News Sentiment](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis) | Jupyter Notebook&nbsp;98% · Python&nbsp;2% |
| [KnowBase](https://github.com/RahulAdyaa/KnowBase) | Python&nbsp;86% · TypeScript&nbsp;12% · CSS&nbsp;1% |
| [TaskForge](https://github.com/RahulAdyaa/taskforge) | JavaScript&nbsp;99% · CSS&nbsp;1% |
| [TerraNode](https://github.com/RahulAdyaa/TerraNode) | TypeScript&nbsp;99% |
| [Retriv](https://github.com/RahulAdyaa/Retriv) | Python&nbsp;50% · JavaScript&nbsp;28% · TypeScript&nbsp;11% |
<!-- languages:end -->

</details>

## 📈 GitHub activity

<!-- calendar:start -->
[![14 Dec 2025 – 14 Dec 2026. Contributions 402, Active days 62, Current streak 8 days, Longest streak 8 days.](activity/contributions.svg)](https://github.com/RahulAdyaa?tab=overview)
<!-- calendar:end -->

<details>
<summary><b>Recent activity and monthly logs</b></summary>

<!-- activity:start -->
- <sub>15 Dec</sub> &nbsp; Merged [hls4ml #1663](https://github.com/fastmachinelearning/hls4ml/pull/1663)
- <sub>14 Dec</sub> &nbsp; Opened [MAPIE #1070](https://github.com/scikit-learn-contrib/MAPIE/pull/1070)
- <sub>14 Dec</sub> &nbsp; Opened [spark-operator #3383](https://github.com/kubeflow/spark-operator/pull/3383)
- <sub>14 Dec</sub> &nbsp; Opened [qutip #3170](https://github.com/qutip/qutip/pull/3170)
- <sub>14 Dec</sub> &nbsp; Opened [prometheus-operator #9102](https://github.com/prometheus-operator/prometheus-operator/pull/9102)

[30 pull requests across 15 projects](activity/README.md) · [5 merged](activity/README.md#merged) · [20 open](activity/README.md#open) · [5 closed](activity/README.md#closed-without-merging)

[December 2026 activity · 109 events](activity/2026-12.md)
<!-- activity:end -->

</details>

---

<h3 align="center">Working on search, Punjabi NLP or scientific Python?</h3>
<p align="center">I’d love to hear what you’re building.</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rahul-adya/"><img height="30" src="assets/portfolio/connect.svg" alt="Connect with Rahul Adya on LinkedIn"></a>
</p>

<img src="assets/portfolio/goodbye.svg" width="100%" alt="">
