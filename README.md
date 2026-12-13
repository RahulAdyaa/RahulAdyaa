<p align="center">
  <img src="assets/header.svg" width="100%" alt="Rahul Adya. Open-source contributor. Finding the quiet bugs in scientific software." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rahul-adya/">LinkedIn</a> ·
  <a href="https://github.com/search?q=author%3ARahulAdyaa+type%3Apr+-user%3ARahulAdyaa&type=pullrequests">Every PR I've opened</a> ·
  <a href="#case-files">Case files</a> ·
  <a href="#things-ive-built">Projects</a>
</p>

Scientific libraries rarely crash loudly. More often a result shifts a little, a setting leaks into the next run, or a check never fires. I go looking for those quiet bugs, reproduce them with a script, fix them in the project's own style, and leave a test behind so they stay fixed.

I also build retrieval (RAG) apps that cite their sources, and tools for Punjabi text. ਪੰਜਾਬੀ

<p align="center">
  <img src="assets/projects-map.svg" width="100%" alt="Ten projects: QuTiP (1 merged), aeon (2 merged, 7 in review), PyBaMM (3 in review), pvlib, MNE-Python, hls4ml, Awkward Array, mlpack, Prometheus Operator (2), Apache Parquet (1 in review each)" />
</p>

## Case files

Three fixes that are already merged, written up the way I'd write a bug report.

<table>
<tr>
<td width="33%" valign="top">

**QuTiP** · quantum physics<br>
<sub>[#3138](https://github.com/qutip/qutip/pull/3138) · merged · my first QuTiP PR</sub>

**Symptom.** `mpi_pmap` crashed with a `TypeError` whenever loky had been imported, even just imported.

**Cause.** A safety check called `hasattr` with three arguments, and the attribute it tested always exists.

**Fix.** Check `_fd is not None`, like the check next to it. Two MPI tests cover both cases.

</td>
<td width="33%" valign="top">

**aeon** · time-series ML<br>
<sub>[#4159](https://github.com/aeon-toolkit/aeon/pull/4159) · merged</sub>

**Symptom.** After one time-limited HIVE-COTE 2 run, later runs stayed time-limited even with the limit set to zero.

**Cause.** The time limit was written into the user's own parameter dictionaries, so it leaked into every later fit.

**Fix.** Copy the dictionaries first. A new test fails on the old code and passes now.

</td>
<td width="33%" valign="top">

**aeon** · test suite<br>
<sub>[#4158](https://github.com/aeon-toolkit/aeon/pull/4158) · merged</sub>

**Symptom.** The RehabPile metadata test wrote into a shared location, so test runs could affect each other.

**Cause.** No isolated directory for its files.

**Fix.** Give the test its own temporary directory with pytest's `tmp_path`.

</td>
</tr>
</table>

## In review

| Project | Pull requests |
|---|---|
| **aeon** · time-series ML | [#4157](https://github.com/aeon-toolkit/aeon/pull/4157) TDE Nyquist fix for long-standing issue [aeon#1646](https://github.com/aeon-toolkit/aeon/issues/1646) · [#4160](https://github.com/aeon-toolkit/aeon/pull/4160) SFA gave different words with and without numba · [#4164](https://github.com/aeon-toolkit/aeon/pull/4164) SFAFast overwrote its own settings · [#4165](https://github.com/aeon-toolkit/aeon/pull/4165) empty k-medoids clusters · [#4169](https://github.com/aeon-toolkit/aeon/pull/4169) · [#4170](https://github.com/aeon-toolkit/aeon/pull/4170) · [#4171](https://github.com/aeon-toolkit/aeon/pull/4171) |
| **PyBaMM** · battery simulation | [#6194](https://github.com/pybamm-team/PyBaMM/pull/6194) end steps on capacity or energy · [#6232](https://github.com/pybamm-team/PyBaMM/pull/6232) accept mAh and mV · [#6247](https://github.com/pybamm-team/PyBaMM/pull/6247) parameter categories |
| **Prometheus Operator** · Kubernetes, Go | [#9081](https://github.com/prometheus-operator/prometheus-operator/pull/9081) Rocket.Chat actions · [#9089](https://github.com/prometheus-operator/prometheus-operator/pull/9089) receiver labels |
| **pvlib** · solar energy | [#2986](https://github.com/pvlib/pvlib-python/pull/2986) new REST2 clear-sky model |
| **mlpack** · ML in C++ | [#4292](https://github.com/mlpack/mlpack/pull/4292) CSV loader and blank lines |
| **Awkward Array** · particle-physics data | [#4652](https://github.com/scikit-hep/awkward/pull/4652) keep NumPy number types |
| **hls4ml** · ML on FPGAs | [#1663](https://github.com/fastmachinelearning/hls4ml/pull/1663) PyTorch `einsum` output shape |
| **MNE-Python** · brain signals | [#14681](https://github.com/mne-tools/mne-python/pull/14681) docs directive check |
| **Apache Parquet** · columnar data, Java | [#4031](https://github.com/apache/parquet-java/pull/4031) geospatial statistics tests |

## How I work

1. **Read the house rules first:** contributing guide, AI policy, how maintainers like issues claimed.
2. **Reproduce before fixing:** a short script that fails on the current code.
3. **Make the smallest change** that matches how the project already does things.
4. **Prove it:** a regression test, and numbers when results or speed are involved.

## Things I've built

<table>
<tr>
<td width="50%" valign="top">

### [HomeAtlas](https://github.com/RahulAdyaa/HomeAtlas)
Ask "where is my warranty card?" and get a cited answer, plus its place in a 3D model of your home. Searches PDFs, photos, sheets and audio with hybrid retrieval.<br>
<sub>Python · Qwen3-VL · E5 · BM25 · 98% retrieval coverage@5 on its own synthetic benchmark</sub>

</td>
<td width="50%" valign="top">

### [Retriv](https://github.com/RahulAdyaa/Retriv)
Question answering over your PDFs: keyword and vector search together, a cross-encoder to rerank, and a semantic cache. Runs locally or in the cloud.<br>
<sub>Python · ChromaDB · Ollama</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [KnowBase](https://github.com/RahulAdyaa/KnowBase)
A starter for a multi-tenant RAG platform: sign-in, credit billing, pgvector retrieval and streaming chat with citations.<br>
<sub>FastAPI · pgvector · React</sub>

</td>
<td width="50%" valign="top">

### [Punjabi News Sentiment](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis) · ਪੰਜਾਬੀ
Collects Punjabi news and fine-tunes XLM-RoBERTa to read the sentiment of headlines.<br>
<sub>Python · Transformers</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [TaskForge](https://github.com/RahulAdyaa/taskforge) · [live](https://taskforge-sepia-one.vercel.app)
Type a goal and AI splits it into prioritized tasks on a real-time Kanban board.<br>
<sub>React · Express · Socket.IO</sub>

</td>
<td width="50%" valign="top">

### [TerraNode](https://github.com/RahulAdyaa/TerraNode) · [live](https://terranode-saas.vercel.app)
A real-time 3D world dashboard built from 30+ public data layers.<br>
<sub>Next.js · Three.js</sub>

</td>
</tr>
</table>

## Toolbox

**Languages:** Python · C++ · Go · Java · TypeScript<br>
**Libraries and tools:** NumPy · pytest · PyTorch · Transformers · FastAPI · React · PostgreSQL · Docker · Kubernetes

---

<p align="center">
  <b>Maintain a scientific library with a bug nobody can pin down?</b><br>
  <a href="https://www.linkedin.com/in/rahul-adya/">Send it my way on LinkedIn.</a>
</p>
