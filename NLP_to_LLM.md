# NLP to LLM: A Practical Overview

## 1. Text Processing and Linguistic Analysis

### Text preprocessing

- **Text cleaning:** Remove irrelevant or inconsistent text.
- **Normalization:** Standardize text format, spelling, case, and whitespace.
- **Tokenization:** Split text into words, subwords, or characters.
- **Stemming:** Reduce words to root-like forms by removing prefixes or suffixes.
- **Lemmatization:** Convert words into meaningful dictionary base forms.
- **Stop-word removal:** Remove common words such as *is*, *the*, *a*, *an*, and *of* that often provide little task-specific information.

### Linguistic analysis

- **Part-of-speech (POS) tagging:** Assign grammatical categories such as noun, verb, adjective, or adverb.
- **Named entity recognition (NER):** Identify and classify entities such as people, organizations, locations, dates, and monetary values.

---

## 2. Text Representation and Embeddings

Embeddings convert text into numerical vectors that capture meaning. They are used for semantic search, similarity, clustering, classification, and retrieval.

| Representation | Granularity | Vector type | Characteristics |
|---|---|---|---|
| Frequency-based | Word or document | Sparse | Simple and interpretable; limited semantic understanding |
| Static word embeddings | Word | Dense | Fixed representations learned from word relationships |
| Contextual embeddings | Token | Dense | Representations vary with surrounding context |
| Transformer embeddings | Token | Dense | Context learned through self-attention |
| Sentence/document embeddings | Sentence or document | Dense | Capture overall semantic meaning |

### Frequency-based representations

- [One-hot encoding](#one-hot-encoding): Represents word identity.
- [Bag of words (BoW)](#bag-of-words-bow): Represents word frequency or presence.
- [TF-IDF](#tf-idf-term-frequency-inverse-document-frequency): Represents word importance relative to the corpus.
- [N-grams](#n-grams): Captures local word order and short phrases.

### Static word embeddings

- Word2Vec: CBOW and Skip-gram
- GloVe
- FastText
- Average Word2Vec

### Contextual embeddings

- **ELMo:** Uses bidirectional LSTM models to produce contextual representations.
- **BERT and RoBERTa:** Use transformer encoders to learn contextual representations.

### Sentence and document embeddings

- SBERT
- Sentence Transformers
- Modern embedding models: E5, BGE, and Nomic Embed

### Fine-tuning and evaluation

- **Fine-tuning:** Adapts an embedding model to a specific task or domain.
- **MTEB:** Massive Text Embedding Benchmark for measuring embedding performance across tasks.

---

## 3. NLP Models

### Neural network architectures

- Artificial neural networks
- Recurrent neural networks (RNN)
- Long short-term memory networks (LSTM)
- Gated recurrent units (GRU)

### Sequence and transformer models

- Seq2Seq encoder-decoder architectures
- Attention mechanisms
- Transformers:
  - **BERT:** Encoder-only
  - **GPT:** Decoder-only
  - **T5:** Encoder-decoder

---

## 4. LLM Engineering

- Pre-training
- Fine-tuning
- Instruction fine-tuning (IFT)
- Parameter-efficient fine-tuning (PEFT)
- LoRA
- QLoRA
- Retrieval-augmented generation (RAG)
- Vector databases
- Reranking
- Prompt engineering
- Function calling
- Tool calling
- LLM evaluation
- Agentic AI and workflows

---

# Text Data and Core Concepts

## Text data hierarchy

| Level | Description |
|---|---|
| **Corpus** | Collection of documents |
| **Document** | Sequence of words or tokens |
| **Word/Token** | Individual text unit |
| **Vocabulary** | Set of unique words or tokens |

# Frequency-Based Representations

## One-hot encoding

One-hot encoding creates vectors for individual words, not directly for entire sentences.
A sentence can be represented as a sequence or matrix of its word vectors.

### Process

1. **Vocabulary creation:** Identify all unique words in the corpus.
2. **Vector assignment:** Assign each word a binary vector containing one `1` and all remaining values set to `0`.
3. **Sentence representation:** Represent a sentence as a sequence or matrix of word vectors.

### Example

```text
Sentences:
  S1: I love AI
  S2: I love Python

Vocabulary: [I, love, AI, Python]
Vocabulary size: 4

I      -> [1, 0, 0, 0]
love   -> [0, 1, 0, 0]
AI     -> [0, 0, 1, 0]
Python -> [0, 0, 0, 1]

Sentence vectors:
  S1 -> [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]
  S2 -> [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]]
```

---

## Bag of words (BoW)

BoW is a frequency-based representation whose vector length equals the vocabulary size.

### Process

1. **Vocabulary creation:** Identify all unique words in the corpus.
2. **Vectorization:** Count the occurrence of every vocabulary word in each document.
3. **Document representation:** Represent each document or sentence as a numerical frequency vector.

### Example

```text
Sentences:
  S1: I love AI
  S2: I love Python
  S3: AI loves AI

Vocabulary: [I, love, AI, Python, loves]
Vocabulary size: 5

S1 -> [1, 1, 1, 0, 0]
S2 -> [1, 1, 0, 1, 0]
S3 -> [0, 0, 2, 0, 1]
```

### BoW variants

| Variant | What it records |
|---|---|
| Binary BoW | Whether a word is present (`1`) or absent (`0`). |
| Count-based BoW | The frequency of each word in a document. |

---

## TF-IDF: Term frequency-inverse document frequency

TF-IDF measures the importance of a word in a document relative to the entire corpus.

### Process

1. **Vocabulary creation:** Identify all unique words in the corpus.
2. **Term frequency (TF):** Calculate how often a term appears in a document.
3. **Document frequency (DF):** Count the number of documents containing the term.
4. **Inverse document frequency (IDF):** Reduce the weight of terms that occur in many documents.
5. **TF-IDF calculation:** Multiply TF by IDF.
6. **Document representation:** Represent each document as a numerical TF-IDF vector.

### Formulas

```text
TF = Term count in document / Total terms in document

IDF = ln(Total number of documents / Number of documents containing the term)

TF-IDF = TF × IDF
```

### Example

```text
Documents:
  D1: I love AI AI
  D2: I love Python
  D3: Python loves coding

Vocabulary: [I, love, AI, Python, loves, coding]
Total documents (N): 3
```

#### Step 1: Term frequency for D1

D1 contains four terms.

| Term | TF |
|---|---:|
| I | 1/4 = 0.250 |
| love | 1/4 = 0.250 |
| AI | 2/4 = 0.500 |
| Python | 0/4 = 0 |
| loves | 0/4 = 0 |
| coding | 0/4 = 0 |

#### Step 2: Inverse document frequency

```text
IDF = ln(N / DF)

I      -> ln(3/2) = 0.405
love   -> ln(3/2) = 0.405
AI     -> ln(3/1) = 1.099
Python -> ln(3/2) = 0.405
loves  -> ln(3/1) = 1.099
coding -> ln(3/1) = 1.099
```

#### Step 3: TF-IDF calculation

```text
I      -> 0.25 × 0.405 = 0.101
love   -> 0.25 × 0.405 = 0.101
AI     -> 0.50 × 1.099 = 0.549
Python -> 0
loves  -> 0
coding -> 0
```

#### Step 4: Final TF-IDF vector

```text
Vocabulary: [I, love, AI, Python, loves, coding]
D1 -> [0.101, 0.101, 0.549, 0, 0, 0]
```

---

## N-grams

N-grams represent text using consecutive sequences of `N` words or tokens, capturing local word order and short-range context.

### Process

1. **Tokenization and generation:** Split text into tokens and generate consecutive sequences based on `N`.
2. **Vocabulary creation:** Identify all unique N-grams in the corpus.
3. **Vectorization and representation:** Count each N-gram and represent each document or sentence as a numerical vector.

### Types

| Type | `N` | Example unit |
|---|---:|---|
| Unigram | 1 | Individual word |
| Bigram | 2 | Consecutive pair of words |
| Trigram | 3 | Consecutive group of three words |

### Example

```text
Sentences:
  S1: I love machine learning and I love AI
  S2: I love deep learning and I love machine learning
```

#### Unigrams (N=1)

```text
Vocabulary: [I, love, machine, learning, and, AI, deep]

S1 -> [2, 2, 1, 1, 1, 1, 0]
S2 -> [2, 2, 1, 2, 1, 0, 1]
```

#### Bigrams (N=2)

```text
Vocabulary:
  [I love, love machine, machine learning, learning and,
   and I, love AI, love deep, deep learning]

S1 -> [2, 1, 1, 1, 1, 1, 0, 0]
S2 -> [2, 1, 1, 1, 1, 0, 1, 1]
```

#### Trigrams (N=3)

```text
Vocabulary:
  [I love machine, love machine learning, machine learning and,
   learning and I, and I love, I love AI, I love deep,
   love deep learning]

S1 -> [1, 1, 1, 1, 1, 1, 0, 0]
S2 -> [1, 1, 0, 1, 1, 0, 1, 1]
```
