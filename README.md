<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://gh.crafter.run/RahulAdyaa?theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://gh.crafter.run/RahulAdyaa?theme=light" />
  <img alt="Rahul Adya's GitHub profile card" src="https://gh.crafter.run/RahulAdyaa?theme=dark" width="100%" />
</picture>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,55:0e7490,100:14b8a6&height=170&section=header&text=Rahul%20Adya&fontSize=48&fontColor=ffffff&fontAlignY=38&desc=Open%20Source%20Contributor%20%E2%80%A2%20Scientific%20Python%20and%20ML%20%E2%80%A2%20RAG%20Systems&descAlignY=60&descSize=17&animation=fadeIn" width="100%" />

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=17&duration=2600&pause=900&color=2DD4BF&center=true&vCenter=true&width=760&height=36&lines=I+fix+bugs+in+the+libraries+scientists+use;Merged+in+QuTiP+and+aeon+%C2%B7+18+PRs+in+review;Python+%C2%B7+C%2B%2B+%C2%B7+Go+%C2%B7+Java+across+10+organizations;I+also+build+RAG+apps+that+cite+their+sources" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rahul-adya/"><img src="https://img.shields.io/badge/LinkedIn-Let's%20connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="https://github.com/search?q=author%3ARahulAdyaa+type%3Apr+-user%3ARahulAdyaa&type=pullrequests"><img src="https://img.shields.io/badge/Open%20source-All%20my%20PRs-14B8A6?style=for-the-badge&logo=github&logoColor=white" /></a>
</p>

---

## 👋 About me

Hi, I'm **Rahul**. I contribute to open-source libraries for science and machine learning: quantum physics, time series, battery simulation, solar energy, brain signals and FPGA tooling.

My favourite kind of work is a small bug with a big blast radius: a result that changes when numba is switched off, a CSV loader that trips over a blank line, a parameter dictionary that quietly changes under you. I reproduce it, write the smallest fix that follows the project's own style, and add a test so it stays fixed.

Outside open source I build retrieval (RAG) apps that answer from your own documents and show where each answer came from, and tools for understanding Punjabi text.

```text
🔭  Working on   →  aeon, PyBaMM and Prometheus Operator fixes
🌱  Learning     →  numerical methods and the internals of scientific Python
🤝  Open to      →  GSoC 2027 · internships · research collaborations
💬  Ask me about →  hybrid search · Indian-language NLP · reproducing tricky bugs
```

---

## 📊 Quick numbers

<table width="100%">
<tr>
<td align="center" width="25%"><h3>3</h3><sub>PRs merged upstream<br/>(QuTiP, aeon)</sub></td>
<td align="center" width="25%"><h3>18</h3><sub>PRs in review</sub></td>
<td align="center" width="25%"><h3>10</h3><sub>open-source organizations</sub></td>
<td align="center" width="25%"><h3>4</h3><sub>languages in upstream PRs<br/>(Python, C++, Go, Java)</sub></td>
</tr>
</table>

---

## 🌍 Open source

| Project | What I did | Status |
|---|---|---|
| **[QuTiP](https://github.com/qutip/qutip)** (quantum physics in Python) | Fixed the resource-tracker check in `mpi_pmap` ([#3138](https://github.com/qutip/qutip/pull/3138)) | ✅ Merged |
| **[aeon](https://github.com/aeon-toolkit/aeon)** (time-series machine learning) | Stopped HIVE-COTE 2 from writing into its components' settings ([#4159](https://github.com/aeon-toolkit/aeon/pull/4159)) · isolated a dataset test with `tmp_path` ([#4158](https://github.com/aeon-toolkit/aeon/pull/4158)) | ✅ 2 merged |
| **aeon** | Nyquist fixes for TDE and SFA, SFAFast parameters, empty k-medoids clusters, and more ([#4157](https://github.com/aeon-toolkit/aeon/pull/4157), [#4160](https://github.com/aeon-toolkit/aeon/pull/4160), [#4164](https://github.com/aeon-toolkit/aeon/pull/4164), [#4165](https://github.com/aeon-toolkit/aeon/pull/4165), [#4169](https://github.com/aeon-toolkit/aeon/pull/4169), [#4170](https://github.com/aeon-toolkit/aeon/pull/4170), [#4171](https://github.com/aeon-toolkit/aeon/pull/4171)) | 🔄 7 in review |
| **[PyBaMM](https://github.com/pybamm-team/PyBaMM)** (battery simulation) | End experiment steps on capacity or energy ([#6194](https://github.com/pybamm-team/PyBaMM/pull/6194)) · accept mAh and mV terminations ([#6232](https://github.com/pybamm-team/PyBaMM/pull/6232)) · fix parameter categories ([#6247](https://github.com/pybamm-team/PyBaMM/pull/6247)) | 🔄 3 in review |
| **[Prometheus Operator](https://github.com/prometheus-operator/prometheus-operator)** (Kubernetes monitoring, Go) | Rocket.Chat action fix ([#9081](https://github.com/prometheus-operator/prometheus-operator/pull/9081)) · receiver labels in Alertmanager config ([#9089](https://github.com/prometheus-operator/prometheus-operator/pull/9089)) | 🔄 2 in review |
| **[mlpack](https://github.com/mlpack/mlpack)** (machine learning in C++) | Safe CSV loading of blank and malformed lines ([#4292](https://github.com/mlpack/mlpack/pull/4292)) | 🔄 In review |
| **[pvlib](https://github.com/pvlib/pvlib-python)** (solar energy modelling) | New REST2 clear-sky model ([#2986](https://github.com/pvlib/pvlib-python/pull/2986)) | 🔄 In review |
| **[Awkward Array](https://github.com/scikit-hep/awkward)** (nested data for physics) | Keep NumPy number types in `ArrayBuilder` ([#4652](https://github.com/scikit-hep/awkward/pull/4652)) | 🔄 In review |
| **[hls4ml](https://github.com/fastmachinelearning/hls4ml)** (ML on FPGAs) | PyTorch `einsum` output shape fix ([#1663](https://github.com/fastmachinelearning/hls4ml/pull/1663)) | 🔄 In review |
| **[MNE-Python](https://github.com/mne-tools/mne-python)** (brain signal analysis) | Docs directive check now reads the whole source ([#14681](https://github.com/mne-tools/mne-python/pull/14681)) | 🔄 In review |
| **[Apache Parquet](https://github.com/apache/parquet-java)** (columnar data, Java) | Geospatial statistics tests through the CLI ([#4031](https://github.com/apache/parquet-java/pull/4031)) | 🔄 In review |

<details>
<summary><b>How I contribute</b> (click to expand)</summary>
<br>

<table>
<tr>
<td align="center" width="25%">📜<br><b>1. Read the rules</b><br><sub>Contributing guide, AI policy, issue etiquette</sub></td>
<td align="center" width="25%">🔍<br><b>2. Reproduce it</b><br><sub>A failing script before any fix</sub></td>
<td align="center" width="25%">🛠<br><b>3. Smallest fix</b><br><sub>In the project's own style</sub></td>
<td align="center" width="25%">🧪<br><b>4. Prove it</b><br><sub>A regression test, plus numbers when it matters</sub></td>
</tr>
</table>

</details>

---

## 🛠 Things I've built

| | Project | What it does | Stack |
|---|---|---|---|
| 🏠 | [**HomeAtlas**](https://github.com/RahulAdyaa/HomeAtlas) | Ask "where is my warranty card?" and get a cited answer plus its spot in a 3D model of your home. Hybrid search over PDFs, photos, sheets and audio; 98% retrieval coverage@5 on its synthetic benchmark | Python · Qwen3-VL · E5 · BM25 |
| 🧠 | [**Retriv**](https://github.com/RahulAdyaa/Retriv) | Question answering over your PDFs with hybrid BM25 + vector search, cross-encoder reranking and semantic caching; runs locally or in the cloud | Python · ChromaDB · Ollama |
| 📚 | [**KnowBase**](https://github.com/RahulAdyaa/KnowBase) | Multi-tenant RAG platform starter: JWT auth, credit billing, pgvector retrieval, streaming chat with citations | FastAPI · pgvector · React |
| ⚡ | [**TaskForge**](https://github.com/RahulAdyaa/taskforge) · [live](https://taskforge-sepia-one.vercel.app) | Type a goal and AI breaks it into prioritized tasks on a real-time Kanban board | React · Express · Socket.IO |
| 🌍 | [**TerraNode**](https://github.com/RahulAdyaa/TerraNode) · [live](https://terranode-saas.vercel.app) | Real-time 3D world dashboard combining 30+ public data layers (aviation, air quality, cyber advisories) | Next.js · Three.js |
| 📰 | [**Punjabi News Sentiment** · ਪੰਜਾਬੀ](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis) | Scrapes Punjabi news and fine-tunes XLM-RoBERTa to classify headline sentiment | Python · Transformers |

---

## 🧰 Toolbox

<p>
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white" />
<img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" />
<img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" />
<img src="https://img.shields.io/badge/TypeScript-007ACC?style=flat-square&logo=typescript&logoColor=white" />
<img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" />
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" />
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" />
<img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" />
<img src="https://img.shields.io/badge/PostgreSQL-336791?style=flat-square&logo=postgresql&logoColor=white" />
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" />
<img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" />
</p>

---

<p align="center">
  <img src="https://streak-stats.demolab.com?user=RahulAdyaa&theme=github-dark-blue&hide_border=true&background=0d1117&ring=2dd4bf&fire=2dd4bf&currStreakLabel=2dd4bf" />
</p>

<h3 align="center">Working on scientific Python, retrieval or Indian-language NLP? Let's talk.</h3>

<p align="center">
  <a href="https://www.linkedin.com/in/rahul-adya/"><img src="https://img.shields.io/badge/LinkedIn-Rahul%20Adya-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:14b8a6,45:0e7490,100:0f172a&height=100&section=footer" width="100%" />
