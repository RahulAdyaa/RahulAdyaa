<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Rahul Adya. Indian-language NLP, retrieval, and scientific Python. A strip chart of 379 contributions over the last year, with the first merges highlighted in December 2026.">
</picture>

Hi, I'm Rahul.

Most of my time lately goes into open source. I pick a scientific library, read it until I find something that is quietly wrong, and send a small fix with a test. My first merges landed this month, in QuTiP and aeon.

### Merged

- **QuTiP** [#3138](https://github.com/qutip/qutip/pull/3138): `mpi_pmap` crashed with a TypeError whenever loky was imported. Fixed the check and added MPI tests.
- **aeon** [#4159](https://github.com/aeon-toolkit/aeon/pull/4159): HIVE-COTE 2 wrote its time limit into the parameter dicts you passed in. It copies them now.
- **aeon** [#4158](https://github.com/aeon-toolkit/aeon/pull/4158): a RehabPile test wrote files into the repo. It uses a temp folder now.

### Open

- **aeon** [#4157](https://github.com/aeon-toolkit/aeon/pull/4157) fixes the long-standing [#1646](https://github.com/aeon-toolkit/aeon/issues/1646), where floating-point noise changed TDE results. Also [#4160](https://github.com/aeon-toolkit/aeon/pull/4160), [#4164](https://github.com/aeon-toolkit/aeon/pull/4164), [#4165](https://github.com/aeon-toolkit/aeon/pull/4165), [#4169](https://github.com/aeon-toolkit/aeon/pull/4169), [#4170](https://github.com/aeon-toolkit/aeon/pull/4170), [#4171](https://github.com/aeon-toolkit/aeon/pull/4171).
- **PyBaMM** [#6194](https://github.com/pybamm-team/PyBaMM/pull/6194) lets experiment steps end on capacity or energy. Also [#6232](https://github.com/pybamm-team/PyBaMM/pull/6232), [#6247](https://github.com/pybamm-team/PyBaMM/pull/6247).
- **pvlib** [#2986](https://github.com/pvlib/pvlib-python/pull/2986) adds the REST2 clear-sky model.
- **Prometheus Operator** [#9081](https://github.com/prometheus-operator/prometheus-operator/pull/9081), [#9089](https://github.com/prometheus-operator/prometheus-operator/pull/9089), [#9092](https://github.com/prometheus-operator/prometheus-operator/pull/9092)
- **mlpack** [#4292](https://github.com/mlpack/mlpack/pull/4292) · **Awkward Array** [#4652](https://github.com/scikit-hep/awkward/pull/4652) · **hls4ml** [#1663](https://github.com/fastmachinelearning/hls4ml/pull/1663) · **MNE-Python** [#14681](https://github.com/mne-tools/mne-python/pull/14681) · **Apache Parquet** [#4031](https://github.com/apache/parquet-java/pull/4031)

### Things I've built

<table>
<tr>
<td width="33%"><a href="https://github.com/RahulAdyaa/HomeAtlas"><img src="assets/shots/homeatlas.jpg" alt="HomeAtlas"></a></td>
<td width="33%"><a href="https://taskforge-sepia-one.vercel.app"><img src="assets/shots/taskforge.jpg" alt="TaskForge"></a></td>
<td width="33%"><a href="https://terranode-saas.vercel.app"><img src="assets/shots/terranode.jpg" alt="TerraNode"></a></td>
</tr>
</table>

- [**HomeAtlas**](https://github.com/RahulAdyaa/HomeAtlas): ask "where is my warranty card?" and get a cited answer, plus where it is in a 3D model of your home.
- [**TaskForge**](https://github.com/RahulAdyaa/taskforge) ([live](https://taskforge-sepia-one.vercel.app)): type a goal and AI breaks it into tasks on a live Kanban board.
- [**TerraNode**](https://github.com/RahulAdyaa/TerraNode) ([live](https://terranode-saas.vercel.app)): a 3D globe dashboard built on 30+ public data layers.
- [**Retriv**](https://github.com/RahulAdyaa/Retriv): question answering over your PDFs, with hybrid search and reranking. Runs locally.
- [**KnowBase**](https://github.com/RahulAdyaa/KnowBase): a multi-tenant RAG starter with FastAPI and pgvector.
- [**Punjabi News Sentiment**](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis): XLM-RoBERTa fine-tuned on Punjabi headlines.

I mostly write Python, plus some C++, Go, Java and TypeScript.

You can find me on [LinkedIn](https://www.linkedin.com/in/rahul-adya/).
