![Rahul Adya — Machine learning and open source](assets/skyline.svg)

I build tools for searching documents and understanding Punjabi text. I also contribute to scientific Python libraries, where I work on the small details that can change how an experiment runs.

[Connect on LinkedIn](https://www.linkedin.com/in/rahul-adya/) &nbsp; · &nbsp; [Browse my repositories](https://github.com/RahulAdyaa?tab=repositories) &nbsp; · &nbsp; [Follow my pull requests](https://github.com/pulls?q=is%3Apr+author%3ARahulAdyaa+is%3Apublic)

## Open source

One question behind my work on **aeon** is whether you can run an experiment twice with the same settings. In HIVECOTEV2, setting a training time limit could change the parameter dictionaries passed in by the caller. [My fix](https://github.com/aeon-toolkit/aeon/pull/4159) keeps those settings intact.

| Project | Merged change |
| --- | --- |
| **aeon** · Time series | [Preserved the caller’s model parameters when training with a time limit](https://github.com/aeon-toolkit/aeon/pull/4159) |
| **aeon** · Testing | [Gave the RehabPile metadata test its own temporary directory](https://github.com/aeon-toolkit/aeon/pull/4158) |
| **QuTiP** · Quantum computing | [Fixed the resource tracker check for parallel jobs in mpi_pmap](https://github.com/qutip/qutip/pull/3138) |

## What I build

### [Retriv](https://github.com/RahulAdyaa/Retriv) · Search inside PDFs

Sometimes you know the exact phrase you're looking for. Other times you can only describe the idea. Retriv searches both ways, then ranks the passages together before generating an answer.

<details>
<summary>How a question becomes an answer</summary>

1. Split the PDF into passages and embed them for semantic search.
2. Run BM25 keyword search alongside vector search in ChromaDB.
3. Use a cross-encoder to score each candidate passage against the question.
4. Pass the highest-ranked passages to the language model as context.

</details>

### [Punjabi News Sentiment Analysis](https://github.com/RahulAdyaa/Punjabi-News-Sentiment-Analysis) · ਪੰਜਾਬੀ

I built a pipeline that collects Punjabi news, prepares labelled examples and fine-tunes XLM-RoBERTa. An interactive app lets you try the model on new text.

### [TerraNode](https://github.com/RahulAdyaa/TerraNode) · Geospatial visualisation

Explore aviation and environmental data on a shared map. Switch between a flat view and a 3D globe to see how patterns change across regions.

---

If you're working on **Indian language NLP**, **retrieval** or **scientific Python**, [I'd love to hear what you're building](https://www.linkedin.com/in/rahul-adya/).
