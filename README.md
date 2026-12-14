<p align="center">
  <img src="assets/portfolio/hello.svg" width="100%" alt="Hey, I'm Rahul Adya 👋 Scientific Python, machine learning and open source." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rahul-adya/"><img height="30" src="assets/portfolio/connect.svg" alt="LinkedIn"></a>&nbsp;
  <a href="https://github.com/search?q=author%3ARahulAdyaa+is%3Apr+is%3Apublic+-user%3ARahulAdyaa&amp;type=pullrequests"><img height="30" src="assets/portfolio/pulls.svg" alt="Pull requests"></a>&nbsp;
  <a href="activity/README.md"><img height="30" src="assets/portfolio/activity.svg" alt="Activity log"></a>
</p>

## 👋 A little about me

I’m **Rahul Adya**. I work on scientific Python libraries, build search tools and train models on Punjabi text.

One question I’ve been working on in [QuTiP](https://github.com/qutip/qutip/pull/3170) is how to swap two qubits without copying millions of zeros. On one sparse matrix, my proposed change brought the time down from **771 ms to 4.7 ms**.

<details>
<summary>What got faster, and where it got slower</summary>

The old path expanded the whole matrix in memory. My version moves only the stored entries. The numbers above are the best of five runs on an 8,192-dimensional Heisenberg chain.

There’s a cost to sorting the entries. On a fully populated 1,024 × 1,024 matrix stored in the same sparse format, one swap took **41 ms instead of 19 ms**. [Benchmark and code](https://github.com/qutip/qutip/pull/3170)

</details>

My most practical side project is [**HomeAtlas**](https://github.com/RahulAdyaa/HomeAtlas). It’s the one that can tell you which drawer to open.

## 💡 Patent

<a href="https://search.ipindia.gov.in/IPOJournal/Journal/ViewJournal?FileName=ipo-docs%5cIPIndia_Docs%5cPAT%5c2025%5c41_2025%5cOfficial+Journal+%2841-2025%29+10.10.2025%29+1st+part.pdf#page=176"><img src="assets/portfolio/mirror.svg" width="100%" alt="A Multimodal Health Monitoring System via Smart Mirror and Wearable Synchronization. Indian patent application 202511089243 A."></a>

I’m a **co-inventor** of a health monitoring system developed at **Thapar Institute of Engineering and Technology**. A smartwatch sends health and activity readings wirelessly to a smart mirror, where you can see them alongside your reflection.

**Filed** 18 September 2025 · **Published** 10 October 2025 · [Indian Patent Office Journal, 202511089243 A](https://search.ipindia.gov.in/IPOJournal/Journal/ViewJournal?FileName=ipo-docs%5cIPIndia_Docs%5cPAT%5c2025%5c41_2025%5cOfficial+Journal+%2841-2025%29+10.10.2025%29+1st+part.pdf#page=176)

## 🌍 Open source

<!-- upstream:start -->
<a href="activity/README.md"><img src="activity/upstream.svg" width="100%" alt="My pull requests to other projects. 30 pull requests, 4 merged, 21 open, 15 projects." /></a>

### Recently merged

| Pull request | What changed |
| --- | --- |
| [**Prometheus Operator**&nbsp;#9081](https://github.com/prometheus-operator/prometheus-operator/pull/9081) | Alertmanager rejected Rocket.Chat alerts because two unsupported flags appeared in the config. I left them out when unset. [Test](https://github.com/prometheus-operator/prometheus-operator/blob/a6f982ebd379d54ce99c968153b823a2c7c2c794/pkg/alertmanager/amcfg_test.go#L5600-L5618) |
| [**aeon**&nbsp;#4158](https://github.com/aeon-toolkit/aeon/pull/4158) | I gave the RehabPile test its own temporary directory so files from one run can’t affect the next. [Test](https://github.com/aeon-toolkit/aeon/blob/2c5e135ac0be0f8db5dedbfc92c477f77d5950aa/aeon/datasets/tests/test_rehabpile_loader.py#L98-L112) |
| [**aeon**&nbsp;#4159](https://github.com/aeon-toolkit/aeon/pull/4159) | A time limit could carry over to the next training run. HIVE-COTE now copies the caller’s settings before changing them. [Test](https://github.com/aeon-toolkit/aeon/blob/bde2d3bc189cde284d4c4a1db6595d90a65892ee/aeon/classification/hybrid/tests/test_hc.py#L145) |
| [**QuTiP**&nbsp;#3138](https://github.com/qutip/qutip/pull/3138) | Importing `loky` could crash a parallel job before it started. I fixed the resource tracker check and added two MPI tests. [Test](https://github.com/qutip/qutip/blob/d9f94e80021cd5f2469e2eff6c6de30354c99ada/tests/solver/test_parallel.py#L227-L254) |

<details>
<summary><b>21 open pull requests</b> grouped by project</summary>

| Project | Pull requests |
| --- | --- |
| [aeon-toolkit/aeon](https://github.com/aeon-toolkit/aeon) | [#4171](https://github.com/aeon-toolkit/aeon/pull/4171) · [#4170](https://github.com/aeon-toolkit/aeon/pull/4170) · [#4169](https://github.com/aeon-toolkit/aeon/pull/4169) · [#4165](https://github.com/aeon-toolkit/aeon/pull/4165) · [#4164](https://github.com/aeon-toolkit/aeon/pull/4164) · [#4160](https://github.com/aeon-toolkit/aeon/pull/4160) · [#4157](https://github.com/aeon-toolkit/aeon/pull/4157) |
| [prometheus-operator/prometheus-operator](https://github.com/prometheus-operator/prometheus-operator) | [#9102](https://github.com/prometheus-operator/prometheus-operator/pull/9102) · [#9092](https://github.com/prometheus-operator/prometheus-operator/pull/9092) · [#9089](https://github.com/prometheus-operator/prometheus-operator/pull/9089) |
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | [#6247](https://github.com/pybamm-team/PyBaMM/pull/6247) · [#6232](https://github.com/pybamm-team/PyBaMM/pull/6232) · [#6194](https://github.com/pybamm-team/PyBaMM/pull/6194) |
| [apache/parquet-java](https://github.com/apache/parquet-java) | [#4031](https://github.com/apache/parquet-java/pull/4031) |
| [fastmachinelearning/hls4ml](https://github.com/fastmachinelearning/hls4ml) | [#1663](https://github.com/fastmachinelearning/hls4ml/pull/1663) |
| [kubeflow/spark-operator](https://github.com/kubeflow/spark-operator) | [#3383](https://github.com/kubeflow/spark-operator/pull/3383) |
| [mlpack/mlpack](https://github.com/mlpack/mlpack) | [#4292](https://github.com/mlpack/mlpack/pull/4292) |
| [mne-tools/mne-python](https://github.com/mne-tools/mne-python) | [#14681](https://github.com/mne-tools/mne-python/pull/14681) |
| [qutip/qutip](https://github.com/qutip/qutip) | [#3170](https://github.com/qutip/qutip/pull/3170) |
| [scikit-hep/awkward](https://github.com/scikit-hep/awkward) | [#4652](https://github.com/scikit-hep/awkward/pull/4652) |
| [scikit-learn-contrib/MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | [#1070](https://github.com/scikit-learn-contrib/MAPIE/pull/1070) |

</details>

[All pull requests and outcomes](activity/README.md#pull-requests-to-other-projects)
<!-- upstream:end -->

## 🏠 [HomeAtlas](https://github.com/RahulAdyaa/HomeAtlas)

<a href="https://github.com/RahulAdyaa/HomeAtlas"><img src="assets/portfolio/homeatlas.svg" width="100%" alt="Example search for a warranty card. The saved location is the top drawer of the study desk."></a>

A PDF can tell you when the warranty expires. Finding the original card is a different problem. I built HomeAtlas so you can save the document and its physical location together, then jump from a search result to the right spot in a 3D model of your home.

In a [retrieval test](https://github.com/RahulAdyaa/HomeAtlas/blob/main/evaluation/RAG_EVALUATION_REPORT.md#L20-L24), **119 of 121 synthetic questions** returned a relevant source in the first five results.

<details>
<summary><b>How the search works</b> · See the app and the retrieval steps</summary>

1. Save a photo, PDF or recording and assign it a place in the house.
2. Match exact words with BM25, related phrases with multilingual E5 and visual details with SigLIP2.
3. Combine the rankings and give the most relevant evidence to Qwen3-VL.
4. Open the cited file or go to the saved location. If the evidence is too weak, the app says so.

[![HomeAtlas 3D room editor with fictional household records](assets/portfolio/rooms.png)](https://github.com/RahulAdyaa/HomeAtlas)

</details>

## 🧩 More projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis"><img src="assets/portfolio/punjabi.svg" width="100%" alt="Punjabi corpus of 3,899 labelled articles. 2,058 neutral, 1,186 negative and 655 positive."></a>
<h3><a href="https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis">Punjabi News Sentiment</a></h3>
I trained a classifier on Punjabi headlines. Neutral stories outnumbered positive ones three to one, so I weighted the classes during training.
<br><br><a href="https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis/blob/main/Labelled%20Dataset.csv">Explore the dataset</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/RahulAdyaa/Retriv"><img src="assets/portfolio/retriv.svg" width="100%" alt="Retriv combines keyword and semantic search, then reranks the matches."></a>
<h3><a href="https://github.com/RahulAdyaa/Retriv">Retriv</a></h3>
A PDF search tool for when you remember the idea but forget the wording. A cross-encoder scores each passage against the question.
<br><br><a href="https://github.com/RahulAdyaa/Retriv/blob/main/research-rag/backend/app/services/retriever.py#L75-L99">See the retrieval code</a>
</td>
</tr>
</table>

- [**KnowBase**](https://github.com/RahulAdyaa/KnowBase) shows the source documents before the first word of the answer appears.
- [**TerraNode**](https://github.com/RahulAdyaa/TerraNode) puts live flights and weather radar on the same 3D globe.
- [**TaskForge**](https://github.com/RahulAdyaa/taskforge) helps plan work around priorities, time estimates and the tasks already on each teammate’s plate.

## ◈ Tech Stack

### 🧠 AI / ML

<p>
  <img src="assets/portfolio/python.svg" height="30" alt="Python">
  <img src="assets/portfolio/pytorch.svg" height="30" alt="PyTorch">
  <img src="assets/portfolio/huggingface.svg" height="30" alt="Hugging Face">
  <img src="assets/portfolio/scikitlearn.svg" height="30" alt="scikit-learn">
  <img src="assets/portfolio/numpy.svg" height="30" alt="NumPy">
  <br>
  <img src="assets/portfolio/nlp.svg" height="30" alt="NLP">
  <img src="assets/portfolio/rag.svg" height="30" alt="Multimodal RAG">
  <img src="assets/portfolio/hybrid.svg" height="30" alt="Hybrid search">
  <img src="assets/portfolio/fine.svg" height="30" alt="LLM fine-tuning">
  <img src="assets/portfolio/ragas.svg" height="30" alt="Ragas">
</p>

### ⚙️ Systems & Backend

<p>
  <img src="assets/portfolio/cplusplus.svg" height="30" alt="C++">
  <img src="assets/portfolio/fastapi.svg" height="30" alt="FastAPI">
  <img src="assets/portfolio/django.svg" height="30" alt="Django">
  <img src="assets/portfolio/nodedotjs.svg" height="30" alt="Node.js">
  <img src="assets/portfolio/express.svg" height="30" alt="Express">
  <br>
  <img src="assets/portfolio/redis.svg" height="30" alt="Redis">
  <img src="assets/portfolio/docker.svg" height="30" alt="Docker">
  <img src="assets/portfolio/git.svg" height="30" alt="Git">
  <img src="assets/portfolio/postman.svg" height="30" alt="Postman">
  <img src="assets/portfolio/api.svg" height="30" alt="REST APIs">
</p>

### 🌐 Product & Data

<p>
  <img src="assets/portfolio/react.svg" height="30" alt="React">
  <img src="assets/portfolio/nextdotjs.svg" height="30" alt="Next.js">
  <img src="assets/portfolio/typescript.svg" height="30" alt="TypeScript">
  <img src="assets/portfolio/javascript.svg" height="30" alt="JavaScript">
  <img src="assets/portfolio/threedotjs.svg" height="30" alt="Three.js">
  <br>
  <img src="assets/portfolio/postgresql.svg" height="30" alt="PostgreSQL">
  <img src="assets/portfolio/sql.svg" height="30" alt="SQL">
  <img src="assets/portfolio/mongodb.svg" height="30" alt="MongoDB">
  <img src="assets/portfolio/pgvector.svg" height="30" alt="pgvector">
  <img src="assets/portfolio/chroma.svg" height="30" alt="ChromaDB">
</p>

## 📈 GitHub activity

[![Daily public GitHub events over the two weeks ending on my latest active day](activity/fortnight.svg)](activity/README.md)

<!-- activity:start -->
- <sub>14 Dec</sub> &nbsp; Opened [MAPIE #1070](https://github.com/scikit-learn-contrib/MAPIE/pull/1070) — Accept the maximum feasible split conformal confidence level
- <sub>14 Dec</sub> &nbsp; Opened [spark-operator #3383](https://github.com/kubeflow/spark-operator/pull/3383) — Keep the server service selecting the pod after sparkVersion changes
- <sub>14 Dec</sub> &nbsp; Opened [qutip #3170](https://github.com/qutip/qutip/pull/3170) — Keep tensor\_swap sparse with a new data.permute.tensor
- <sub>14 Dec</sub> &nbsp; Opened [prometheus-operator #9102](https://github.com/prometheus-operator/prometheus-operator/pull/9102) — Support inline TLS ca, cert and key in Alertmanager secret config
- <sub>14 Dec</sub> &nbsp; Merged [prometheus-operator #9081](https://github.com/prometheus-operator/prometheus-operator/pull/9081) — Don't emit unset Rocket.Chat action flags

[30 pull requests across 15 projects](activity/README.md) · [4 merged](activity/README.md#merged) · [21 open](activity/README.md#open) · [5 closed](activity/README.md#closed-without-merging)

[December 2026 activity · 107 events](activity/2026-12.md)
<!-- activity:end -->

---

<p align="center">
  Working on Punjabi NLP, search or scientific Python? <a href="https://www.linkedin.com/in/rahul-adya/"><b>Let’s talk.</b></a>
</p>

<img src="assets/portfolio/goodbye.svg" width="100%" alt="">
