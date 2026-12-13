<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Rahul Adya. Open-source contributor. I find the quiet bugs in scientific software and fix them for good." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rahul-adya/"><img src="assets/btn-linkedin.svg" height="40" alt="LinkedIn" /></a>&nbsp;
  <a href="https://github.com/search?q=author%3ARahulAdyaa+type%3Apr+-user%3ARahulAdyaa&type=pullrequests"><img src="assets/btn-prs.svg" height="40" alt="All my pull requests" /></a>&nbsp;
  <a href="#case-files"><img src="assets/btn-cases.svg" height="40" alt="Case files" /></a>&nbsp;
  <a href="#things-ive-built"><img src="assets/btn-projects.svg" height="40" alt="Projects" /></a>
</p>

<p align="center">
  <img src="assets/stats.svg" width="100%" alt="3 merged upstream, 18 pull requests in review, 10 open-source projects, 4 languages, 379 contributions this year" />
</p>

Scientific libraries rarely crash loudly. More often a result shifts a little, a setting leaks into the next run, or a check never fires. I hunt for those quiet bugs, reproduce them with a script, fix them in each project's own style, and leave a test behind so they stay fixed. Outside open source I build retrieval apps that cite their sources, and tools for Punjabi text (ਪੰਜਾਬੀ).

<p align="center">
  <img src="assets/projects-map.svg" width="100%" alt="Ten projects: QuTiP 1 merged, aeon 2 merged and 7 in review, PyBaMM 3 in review, Prometheus Operator 2 in review, pvlib, MNE-Python, hls4ml, Awkward Array, mlpack and Apache Parquet 1 in review each" />
</p>

## Case files

Three merged fixes, written up the way I'd file a bug report. Click a card to open the pull request.

<a href="https://github.com/qutip/qutip/pull/3138"><img src="assets/case-qutip.svg" width="100%" alt="QuTiP #3138: mpi_pmap TypeError when loky is imported; fixed the guard and added two MPI tests" /></a>
<a href="https://github.com/aeon-toolkit/aeon/pull/4159"><img src="assets/case-aeon-hc2.svg" width="100%" alt="aeon #4159: HIVE-COTE 2 time limit leaked into user parameter dictionaries; copy them first, with a regression test" /></a>
<a href="https://github.com/aeon-toolkit/aeon/pull/4158"><img src="assets/case-aeon-test.svg" width="100%" alt="aeon #4158: RehabPile metadata test isolated with tmp_path" /></a>

### In review

| Project | Pull requests |
|---|---|
| <img src="https://github.com/aeon-toolkit.png?size=40" height="20" align="center" />&nbsp; **aeon** · time-series ML | [#4157](https://github.com/aeon-toolkit/aeon/pull/4157) TDE Nyquist fix for long-standing [aeon#1646](https://github.com/aeon-toolkit/aeon/issues/1646) · [#4160](https://github.com/aeon-toolkit/aeon/pull/4160) SFA gave different words with and without numba · [#4164](https://github.com/aeon-toolkit/aeon/pull/4164) SFAFast overwrote its own settings · [#4165](https://github.com/aeon-toolkit/aeon/pull/4165) empty k-medoids clusters · [#4169](https://github.com/aeon-toolkit/aeon/pull/4169) · [#4170](https://github.com/aeon-toolkit/aeon/pull/4170) · [#4171](https://github.com/aeon-toolkit/aeon/pull/4171) |
| <img src="https://github.com/pybamm-team.png?size=40" height="20" align="center" />&nbsp; **PyBaMM** · battery simulation | [#6194](https://github.com/pybamm-team/PyBaMM/pull/6194) end steps on capacity or energy · [#6232](https://github.com/pybamm-team/PyBaMM/pull/6232) accept mAh and mV · [#6247](https://github.com/pybamm-team/PyBaMM/pull/6247) parameter categories |
| <img src="https://github.com/prometheus-operator.png?size=40" height="20" align="center" />&nbsp; **Prometheus Operator** · Go | [#9081](https://github.com/prometheus-operator/prometheus-operator/pull/9081) Rocket.Chat actions · [#9089](https://github.com/prometheus-operator/prometheus-operator/pull/9089) receiver labels |
| <img src="https://github.com/pvlib.png?size=40" height="20" align="center" />&nbsp; **pvlib** · solar energy | [#2986](https://github.com/pvlib/pvlib-python/pull/2986) new REST2 clear-sky model |
| <img src="https://github.com/mlpack.png?size=40" height="20" align="center" />&nbsp; **mlpack** · C++ | [#4292](https://github.com/mlpack/mlpack/pull/4292) CSV loader and blank lines |
| <img src="https://github.com/scikit-hep.png?size=40" height="20" align="center" />&nbsp; **Awkward Array** · physics data | [#4652](https://github.com/scikit-hep/awkward/pull/4652) keep NumPy number types |
| <img src="https://github.com/fastmachinelearning.png?size=40" height="20" align="center" />&nbsp; **hls4ml** · ML on FPGAs | [#1663](https://github.com/fastmachinelearning/hls4ml/pull/1663) PyTorch `einsum` output shape |
| <img src="https://github.com/mne-tools.png?size=40" height="20" align="center" />&nbsp; **MNE-Python** · brain signals | [#14681](https://github.com/mne-tools/mne-python/pull/14681) docs directive check |
| <img src="https://github.com/apache.png?size=40" height="20" align="center" />&nbsp; **Apache Parquet** · Java | [#4031](https://github.com/apache/parquet-java/pull/4031) geospatial statistics tests |

## Things I've built

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/RahulAdyaa/HomeAtlas"><img src="assets/shots/homeatlas.jpg" width="100%" alt="HomeAtlas 3D home view" /></a>
<h3><a href="https://github.com/RahulAdyaa/HomeAtlas">HomeAtlas</a></h3>
Ask "where is my warranty card?" and get a cited answer plus its spot in a 3D model of your home. Hybrid search over PDFs, photos, sheets and audio.<br>
<sub><b>Python · Qwen3-VL · E5 · BM25</b> · 98% retrieval coverage@5 on its synthetic benchmark</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/RahulAdyaa/Retriv"><img src="assets/shots/retriv.svg" width="100%" alt="Retriv pipeline diagram" /></a>
<h3><a href="https://github.com/RahulAdyaa/Retriv">Retriv</a></h3>
Question answering over your PDFs: keyword and vector search together, a cross-encoder to rerank, and a semantic cache. Runs locally or in the cloud.<br>
<sub><b>Python · ChromaDB · Ollama</b></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://taskforge-sepia-one.vercel.app"><img src="assets/shots/taskforge.jpg" width="100%" alt="TaskForge landing page" /></a>
<h3><a href="https://github.com/RahulAdyaa/taskforge">TaskForge</a> · <a href="https://taskforge-sepia-one.vercel.app">live</a></h3>
Type a goal and AI splits it into prioritized tasks on a real-time Kanban board.<br>
<sub><b>React · Express · Socket.IO</b></sub>
</td>
<td width="50%" valign="top">
<a href="https://terranode-saas.vercel.app"><img src="assets/shots/terranode.jpg" width="100%" alt="TerraNode landing page" /></a>
<h3><a href="https://github.com/RahulAdyaa/TerraNode">TerraNode</a> · <a href="https://terranode-saas.vercel.app">live</a></h3>
A real-time 3D world dashboard built from 30+ public data layers.<br>
<sub><b>Next.js · Three.js</b></sub>
</td>
</tr>
</table>

**Also:** [KnowBase](https://github.com/RahulAdyaa/KnowBase), a multi-tenant RAG platform starter (FastAPI, pgvector, streaming chat with citations) · [Punjabi News Sentiment](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis), XLM-RoBERTa fine-tuned on Punjabi headlines.

<p align="center">
  <img src="assets/skyline.svg" width="100%" alt="Isometric 3D skyline of the last year of GitHub contributions" />
</p>

## Toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,cpp,go,java,ts,pytorch,fastapi,react,postgres,docker,kubernetes,git,linux&theme=dark&perline=13" alt="Python, C++, Go, Java, TypeScript, PyTorch, FastAPI, React, PostgreSQL, Docker, Kubernetes, Git, Linux" />
</p>

<details>
<summary><b>How I work</b></summary>
<br>

1. **Read the house rules first:** contributing guide, AI policy, how maintainers like issues claimed.
2. **Reproduce before fixing:** a short script that fails on the current code.
3. **Make the smallest change** that matches how the project already does things.
4. **Prove it:** a regression test, and numbers when results or speed are involved.

</details>

<p align="center"><img src="assets/footer.svg" width="100%" alt="" /></p>

<p align="center">
  <b>Maintain a scientific library with a bug nobody can pin down?</b><br>
  <a href="https://www.linkedin.com/in/rahul-adya/">Send it my way.</a>
</p>
