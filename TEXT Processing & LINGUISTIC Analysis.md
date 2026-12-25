





1. TEXT Processing & LINGUISTIC Analysis
   - TEXT PREPROCESSING  : Text Cleaning, Normalization, Tokenization, Stemming, Lemmatization, stop words
   - LINGUISTIC ANALYSIS : POS Tagging, Named Entity Recognition (NER)






2. TEXT REPRESENTATION & EMBEDDINGS : Converts text into numerical vectors that capture meaning; used for semantic search, similarity and clustering.


    1. **FREQUENCY-BASED REPRESENTATIONS**        : Sparse vectors | Word / Document level | Frequency-based, limited semantic understanding
       - One-Hot Encoding (Word identity)
       - BoW (Word frequency)
       - TF-IDF (Word importance)
       - N-Grams (Local word order and phrases)
       - FastText


    2. **ML-BASED STATIC WORD EMBEDDINGS**        : Dense vectors | Word level | Fixed representations learned from word relationships
       - Word2Vec (CBOW, Skip-gram), GloVe
       - Average Word2Vec


    3. **DL-BASED CONTEXTUAL EMBEDDINGS**         : Dense vectors | Token level | Representations vary with surrounding context
       - ELMo (BiLSTM-based)


    4. **TRANSFORMER-BASED CONTEXTUAL EMBEDDINGS**: Dense vectors | Token level | Contextual representations learned using self-attention
       - BERT, RoBERTa


    5. **LLM-BASED SENTENCE/DOCUMENT EMBEDDINGS** : Dense vectors | Sentence / Document level | Captures overall semantic meaning
       - SBERT, Sentence Transformers
       - Modern LLM Embedding Models (E5, BGE, Nomic Embed)


    6. **FINE-TUNING & EVALUATION**          : Adapting embedding models to specific tasks and measuring performance
      - Fine-Tuning
      - MTEB (Massive Text Embedding Benchmark)


3. NLP Models - ANN, Transformers
   - RNN, LSTM, GRU
   - Seq2Seq (Encoder-Decoder), Attention Mechanism
   - Transformers: BERT (Encoder-only), GPT (Decoder-only), T5 (Encoder-Decoder)
   

4. LLM Engineering
   - Pre-training, Fine-tuning, Instruction Fine-Tuning (IFT)
   - Parameter-Efficient Fine-Tuning (PEFT), LoRA, QLoRA
   - RAG, Vector Databases, Reranking
   - Prompt Engineering, Function Calling, Tool Calling
   - LLM Evaluation, Agentic AI & Workflows


**TEXT DATA HIERARCHY:**    Corpus (Collection of Documents) --> Document (Sequence of Words/Tokens) --> word/Token (Individual Text Unit) --> Vocabulary (Set of Unique Words/Tokens)


Tokenization       : Splitting text into smaller units (words, subwords or characters).
Stemming           : Reducing words to root-like forms by removing prefixes or suffixes.
Lemmatization      : Converting words into meaningful dictionary base forms (lemmas).

Stop Words         : Common words (e.g., is, the, a, an, of) often removed during text preprocessing due to low informational value.

POS Tagging        : Assigning grammatical categories (Noun, Verb, Adjective, Adverb, etc.) to words based on their role in a sentence.

NER                : Identifying and classifying entities in text, such as names of people, organizations, locations, dates, and money.






**ONE-HOT ENCODING:** It creates vectors for individual words, not directly for entire sentences. A sentence can be represented as a sequence or matrix of those word vectors.


    1. Vocabulary Creation      : Identify all unique words (tokens) across the text corpus.
    2. Vector Assignment        : Assign each word a unique binary vector (one 1 and remaining 0s).
    3. Sentence Representation  : Represent each sentence as a sequence/matrix of its word vectors.



    Ex:
        Sentences:
            S1: I love AI
            S2: I love Python

       

        Vocabulary: [I, love, AI, Python]  (Vocabulary Size = 4)
        I      → [1, 0, 0, 0]
        love   → [0, 1, 0, 0]
        AI     → [0, 0, 1, 0]
        Python → [0, 0, 0, 1]



        Sentence Vectors:
        S1 → [[1,0,0,0], [0,1,0,0], [0,0,1,0]]
        S2 → [[1,0,0,0], [0,1,0,0], [0,0,0,1]]



**BAG OF WORDS (BoW):** Frequency-based; Vector length = vocabulary size; Captures word frequency.


    1. Vocabulary Creation    : Identify all unique words (tokens) across the text corpus.
    2. Vectorization          : Count the frequency of each vocabulary word in every document/sentence.
    3. Document Representation: Represent each document/sentence as a numerical frequency vector.



    Example:
        Sentences:
            S1: I love AI
            S2: I love Python
            S3: AI loves AI



        Vocabulary: [I, love, AI, Python, loves]  (Vocabulary Size = 5)

        S1 → [1, 1, 1, 0, 0]
        S2 → [1, 1, 0, 1, 0]
        S3 → [0, 0, 2, 0, 1]


    BAG OF WORDS (BoW):
        1. Binary BoW   : Records word presence or absence (1 = present, 0 = absent).
        2. Count-Based BoW : Records the frequency of each word in a document/sentence.




**TF-IDF (TERM FREQUENCY–INVERSE DOCUMENT FREQUENCY):**    Measures the importance of a word in a document relative to the entire corpus.


    1. Vocabulary Creation        : Identify all unique words (tokens) across the text corpus.
    2. Term Frequency (TF)        : Calculate how frequently each word occurs in a document.                TF = Term Count in Document / Total Terms in Document
    3. Document Frequency (DF)    : Count no. of documents containing each word.                     
    4. Inverse Document Frequency : Reduce the weight of words appearing across many documents.             IDF = loge(Total Number of Documents / Documents Containing the Term)
    5. TF-IDF Vectorization       : Multiply TF by IDF to calculate the importance score of each word.
    6. Document Representation    : Represent each document as a numerical TF-IDF vector.


    **EX:**
        Documents:
            D1: I love AI AI
            D2: I love Python
            D3: Python loves coding



        Vocabulary: [I, love, AI, Python, loves, coding]
        Total Documents (N) = 3



        CALCULATE TF-IDF FOR D1:

        1. TERM FREQUENCY (TF):
            Total terms in D1 = 4

            I      → 1/4 = 0.25
            love   → 1/4 = 0.25
            AI     → 2/4 = 0.50
            Python → 0/4 = 0
            loves  → 0/4 = 0
            coding → 0/4 = 0

        2. INVERSE DOCUMENT FREQUENCY (IDF):
            IDF = ln(N / DF)

            I      → ln(3/2) = 0.405
            love   → ln(3/2) = 0.405
            AI     → ln(3/1) = 1.099
            Python → ln(3/2) = 0.405
            loves  → ln(3/1) = 1.099
            coding → ln(3/1) = 1.099

        3. TF-IDF CALCULATION:
            TF-IDF = TF × IDF

            I      → 0.25 × 0.405 = 0.101
            love   → 0.25 × 0.405 = 0.101
            AI     → 0.50 × 1.099 = 0.549
            Python → 0
            loves  → 0
            coding → 0

        4. FINAL TF-IDF VECTOR:
            Vocabulary: [I, love, AI, Python, loves, coding]

            D1 → [0.101, 0.101, 0.549, 0, 0, 0]



**N-GRAMS**: Represents text using consecutive sequences of N words (tokens), capturing local word order and short-range context.

    1. Tokenization & N-Gram Generation : Split text into tokens and generate consecutive word sequences based on N.
    2. Vocabulary Creation             : Identify all unique N-grams across the text corpus.
    3. Vectorization & Representation  : Count the frequency of each N-gram and represent each document/sentence as a numerical vector.


    TYPES OF N-GRAMS:
        1. Unigram (N=1) : Individual words.
        2. Bigram  (N=2) : Consecutive pairs of words.
        3. Trigram (N=3) : Consecutive groups of three words.

    EX:
        Sentences:
            S1: I love machine learning and I love AI
            S2: I love deep learning and I love machine learning


        UNIGRAMS (N=1):
            [I, love, machine, learning, and, AI, deep]

            S1 → [2, 2, 1, 1, 1, 1, 0]
            S2 → [2, 2, 1, 2, 1, 0, 1]


        BIGRAMS (N=2):
            [I love, love machine, machine learning, learning and, and I, love AI, love deep, deep learning]

            S1 → [2, 1, 1, 1, 1, 1, 0, 0]
            S2 → [2, 1, 1, 1, 1, 0, 1, 1]


        TRIGRAMS (N=3):
            [I love machine, love machine learning, machine learning and, learning and I, and I love, I love AI, I love deep, love deep learning]

            S1 → [1, 1, 1, 1, 1, 1, 0, 0]
            S2 → [1, 1, 0, 1, 1, 0, 1, 1]



**Word2Vec**:    It is a word embedding technique that uses a shallow ANN to learn semantic relationships & associations between words from a large text corpus. 
             Once trained, it converts words into numerical vectors (embeddings).


            **Common capabilities after training (both CBOW and Skip-gram):**
                1. Identify semantically similar words, synonyms, and related words.
                2. Measure word similarity using cosine similarity.
                3. Performs word analogy tasks (King − Man + Woman ≈ Queen)



            **Architectures:**
                - **CBOW (Continuous Bag of Words):** Predicts a target word using surrounding context words.
                - **Skip-gram:** Predicts surrounding context words using a target word.


 
            **Implementation:**
                - Use pretrained Word2Vec models.
                - Train a custom Word2Vec model from scratch using your own text corpus.

