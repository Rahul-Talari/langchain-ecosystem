# NLP to LLM: A Practical Overview

**Contents:** [1. Text Processing](#1-text-processing-and-linguistic-analysis) · [2. Embeddings](#2-text-representation-and-embeddings) · [3. NLP Models](#3-nlp-models) · [4. LLM Engineering](#4-llm-engineering) · [Explanations](#explanations)

---

## 1. Text Processing and Linguistic Analysis

### 1.1 Text preprocessing

| Step                  | What it does                                                                                                      |
| --------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Text cleaning**     | Remove irrelevant or inconsistent text.                                                                           |
| **Normalization**     | Standardize text format, spelling, case, and whitespace.                                                          |
| **Tokenization**      | Split text into words, subwords, or characters.                                                                   |
| **Stemming**          | Reduce words to root-like forms by removing prefixes or suffixes.                                                 |
| **Lemmatization**     | Convert words into meaningful dictionary base forms.                                                              |
| **Stop-word removal** | Remove common words such as *is*, *the*, *a*, *an*, and *of* that often provide little task-specific information. |

### 1.2 Linguistic analysis

| Task                               | What it does                                                                                         |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------- |
| **Part-of-speech (POS) tagging**   | Assign grammatical categories such as noun, verb, adjective, or adverb.                              |
| **Named entity recognition (NER)** | Identify and classify entities such as people, organizations, locations, dates, and monetary values. |

---

## 2. Text Representation and Embeddings

> Embeddings convert text into numerical vectors that capture meaning.

**Used for:** semantic search · similarity · clustering · classification · retrieval

| Representation               | Granularity          | Vector type | Characteristics                                          |
| ---------------------------- | -------------------- | ----------- | -------------------------------------------------------- |
| Frequency-based              | Word or document     | Sparse      | Simple and interpretable; limited semantic understanding |
| Static word embeddings       | Word                 | Dense       | Fixed representations learned from word relationships    |
| Contextual embeddings        | Token                | Dense       | Representations vary with surrounding context            |
| Transformer embeddings       | Token                | Dense       | Context learned through self-attention                   |
| Sentence/document embeddings | Sentence or document | Dense       | Capture overall semantic meaning                         |

### 2.1 Text data hierarchy
**Corpus** (collection of documents) → **Document** (sequence of words or tokens) → **Word/Token** (individual text unit) · **Vocabulary** (set of unique words or tokens)

### 2.2 Frequency-based representations

- [One-hot encoding](#221-one-hot-encoding) — represents word identity.
- [Bag of words (BoW)](#222-bag-of-words-bow) — represents word frequency or presence.
- [TF-IDF](#223-tf-idf-term-frequency-inverse-document-frequency) — represents word importance relative to the corpus.
- [N-grams](#224-n-grams) — captures local word order and short phrases.

### 2.3 Static word embeddings

- **Word2Vec:** CBOW and Skip-gram
- **GloVe**
- **FastText**
- **Average Word2Vec**

### 2.4 Contextual embeddings

- **ELMo:** Uses bidirectional LSTM models to produce contextual representations.
- **BERT and RoBERTa:** Use transformer encoders to learn contextual representations.

### 2.5 Sentence and document embeddings

- **SBERT**
- **Sentence Transformers**
- **Modern embedding models:** E5, BGE, and Nomic Embed

### 2.6 Fine-tuning and evaluation

- **Fine-tuning:** Adapts an embedding model to a specific task or domain.
- **MTEB:** Massive Text Embedding Benchmark for measuring embedding performance across tasks.

---

## 3. NLP Models

### 3.1 Neural network architectures

- Artificial neural networks (ANN)
- Recurrent neural networks (RNN)
- Long short-term memory networks (LSTM)
- Gated recurrent units (GRU)

### 3.2 Sequence and transformer models

- Seq2Seq encoder-decoder architectures
- Attention mechanisms
- Transformers:

| Model    | Architecture    |
| -------- | --------------- |
| **BERT** | Encoder-only    |
| **GPT**  | Decoder-only    |
| **T5**   | Encoder-decoder |

---

## 4. LLM Engineering

| Area            | Topics                                                              |
| --------------- | ------------------------------------------------------------------- |
| **Training**    | Pre-training · Fine-tuning · Instruction fine-tuning (IFT)          |
| **Efficiency**  | Parameter-efficient fine-tuning (PEFT) · LoRA · QLoRA               |
| **Retrieval**   | Retrieval-augmented generation (RAG) · Vector databases · Reranking |
| **Interaction** | Prompt engineering · Function calling · Tool calling                |
| **Quality**     | LLM evaluation                                                      |
| **Agents**      | Agentic AI and workflows                                            |

---

<br>
<br>

# Explanations

> Detailed explanations and worked examples, following the index above.

## 2. Text Representation and Embeddings

### 2.2 Frequency-based representations

| Method                                                          | Captures                        | Vector per           |
| --------------------------------------------------------------- | ------------------------------- | -------------------- |
| [One-hot encoding](#221-one-hot-encoding)                       | Word identity                   | Word                 |
| [Bag of words (BoW)](#222-bag-of-words-bow)                     | Word frequency or presence      | Document or sentence |
| [TF-IDF](#223-tf-idf-term-frequency-inverse-document-frequency) | Word importance in the corpus   | Document             |
| [N-grams](#224-n-grams)                                         | Local word order, short phrases | Document or sentence |

---

#### 2.2.1 One-hot encoding

> **Key idea:** every word gets a binary vector with a single `1`.
> One-hot encoding creates vectors for individual words, not directly for entire sentences; a sentence is a sequence or matrix of its word vectors.

**Process**

1. **Vocabulary creation** — identify all unique words in the corpus.
2. **Vector assignment** — give each word a binary vector with one `1` and all remaining values `0`.
3. **Sentence representation** — represent a sentence as a sequence or matrix of word vectors.

**Example** — S1: *I love AI* · S2: *I love Python* · Vocabulary size: 4

| Word   | I   | love | AI  | Python |
| ------ | --- | ---- | --- | ------ |
| I      | 1   | 0    | 0   | 0      |
| love   | 0   | 1    | 0   | 0      |
| AI     | 0   | 0    | 1   | 0      |
| Python | 0   | 0    | 0   | 1      |

```text
S1 -> [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]
S2 -> [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]]
```

---

#### 2.2.2 Bag of words (BoW)

> **Key idea:** count how often each vocabulary word appears.
> The vector length equals the vocabulary size.

**Process**

1. **Vocabulary creation** — identify all unique words in the corpus.
2. **Vectorization** — count the occurrence of every vocabulary word in each document.
3. **Document representation** — represent each document or sentence as a numerical frequency vector.

**Example** — Vocabulary size: 5

| Sentence          | I   | love | AI  | Python | loves |
| ----------------- | --- | ---- | --- | ------ | ----- |
| S1: I love AI     | 1   | 1    | 1   | 0      | 0     |
| S2: I love Python | 1   | 1    | 0   | 1      | 0     |
| S3: AI loves AI   | 0   | 0    | 2   | 0      | 1     |

**Variants**

| Variant         | What it records                                  |
| --------------- | ------------------------------------------------ |
| Binary BoW      | Whether a word is present (`1`) or absent (`0`). |
| Count-based BoW | The frequency of each word in a document.        |

---

#### 2.2.3 TF-IDF: Term frequency-inverse document frequency

> **Key idea:** a word matters if it is frequent in *this* document but rare across the corpus.
> TF-IDF measures the importance of a word in a document relative to the entire corpus.

**Process**

1. **Vocabulary creation** — identify all unique words in the corpus.
2. **Term frequency (TF)** — how often a term appears in a document.
3. **Document frequency (DF)** — number of documents containing the term.
4. **Inverse document frequency (IDF)** — reduces the weight of terms that occur in many documents.
5. **TF-IDF calculation** — multiply TF by IDF.
6. **Document representation** — represent each document as a numerical TF-IDF vector.

**Formulas**

```text
TF      = Term count in document / Total terms in document
IDF     = ln(Total number of documents / Number of documents containing the term)
TF-IDF  = TF × IDF
```

**Example** — Total documents (N) = 3

| Document | Text                |
| -------- | ------------------- |
| D1       | I love AI AI        |
| D2       | I love Python       |
| D3       | Python loves coding |

**Steps 1–3 — TF, IDF and TF-IDF for D1** (D1 contains four terms)

| Term   | TF (count / 4) |  DF | IDF = ln(N / DF) |    TF-IDF = TF × IDF |
| ------ | -------------: | --: | ---------------: | -------------------: |
| I      |    1/4 = 0.250 |   2 |  ln(3/2) = 0.405 | 0.25 × 0.405 = 0.101 |
| love   |    1/4 = 0.250 |   2 |  ln(3/2) = 0.405 | 0.25 × 0.405 = 0.101 |
| AI     |    2/4 = 0.500 |   1 |  ln(3/1) = 1.099 | 0.50 × 1.099 = 0.549 |
| Python |        0/4 = 0 |   2 |  ln(3/2) = 0.405 |                    0 |
| loves  |        0/4 = 0 |   1 |  ln(3/1) = 1.099 |                    0 |
| coding |        0/4 = 0 |   1 |  ln(3/1) = 1.099 |                    0 |

**Step 4 — Final TF-IDF vector for D1**

| I     | love  | AI    | Python | loves | coding |
| ----- | ----- | ----- | ------ | ----- | ------ |
| 0.101 | 0.101 | 0.549 | 0      | 0     | 0      |

---

#### 2.2.4 N-grams

> **Key idea:** count runs of `N` consecutive words, so word order is partly kept.
> N-grams capture local word order and short-range context.

**Process**

1. **Tokenization and generation** — split text into tokens and generate consecutive sequences of length `N`.
2. **Vocabulary creation** — identify all unique N-grams in the corpus.
3. **Vectorization and representation** — count each N-gram and represent each document or sentence as a numerical vector.

**Types**

| Type    | `N` | Example unit                     |
| ------- | --: | -------------------------------- |
| Unigram |   1 | Individual word                  |
| Bigram  |   2 | Consecutive pair of words        |
| Trigram |   3 | Consecutive group of three words |

**Example**

- **S1:** *I love machine learning and I love AI*
- **S2:** *I love deep learning and I love machine learning*

**Unigrams (N=1)**

| Sentence | I   | love | machine | learning | and | AI  | deep |
| -------- | --- | ---- | ------- | -------- | --- | --- | ---- |
| S1       | 2   | 2    | 1       | 1        | 1   | 1   | 0    |
| S2       | 2   | 2    | 1       | 2        | 1   | 0   | 1    |

**Bigrams (N=2)**

| Sentence | I love | love machine | machine learning | learning and | and I | love AI | love deep | deep learning |
| -------- | ------ | ------------ | ---------------- | ------------ | ----- | ------- | --------- | ------------- |
| S1       | 2      | 1            | 1                | 1            | 1     | 1       | 0         | 0             |
| S2       | 2      | 1            | 1                | 1            | 1     | 0       | 1         | 1             |

**Trigrams (N=3)**

| Sentence | I love machine | love machine learning | machine learning and | learning and I | and I love | I love AI | I love deep | love deep learning | deep learning and |
| -------- | -------------- | --------------------- | -------------------- | -------------- | ---------- | --------- | ----------- | ------------------ | ----------------- |
| S1       | 1              | 1                     | 1                    | 1              | 1          | 1         | 0           | 0                  | 0                 |
| S2       | 1              | 1                     | 0                    | 1              | 1          | 0         | 1           | 1                  | 1                 |

## 3. NLP Models

_Explanations to be added._

## 4. LLM Engineering

_Explanations to be added._
