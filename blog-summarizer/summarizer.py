"""
Blog Summarizer — NLP Based Text Summarization
Author : Rao Muhammad Raafeh
University: FAST-NUCES, Faisalabad
"""

import nltk
import heapq
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# ── Download required NLTK data ──
nltk.download('punkt',     quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('punkt_tab', quiet=True)


def summarize(text, num_sentences=3):
    """
    Summarizes a long blog post into key sentences.

    Parameters:
        text          : input blog text (string)
        num_sentences : number of sentences in summary (int)

    Returns:
        summary (string)
    """

    # ── STEP 1: Clean the text ──
    clean_text = re.sub(r'\s+', ' ', text)
    clean_text = re.sub(r'[^a-zA-Z\s]', '', clean_text)
    clean_text = clean_text.lower()

    # ── STEP 2: Tokenize into words ──
    words = word_tokenize(clean_text)

    # ── STEP 3: Remove stopwords ──
    stop_words = set(stopwords.words('english'))
    filtered_words = [w for w in words if w not in stop_words]

    # ── STEP 4: Count word frequency ──
    word_freq = {}
    for word in filtered_words:
        word_freq[word] = word_freq.get(word, 0) + 1

    # ── STEP 5: Normalize frequencies ──
    max_freq = max(word_freq.values())
    for word in word_freq:
        word_freq[word] = word_freq[word] / max_freq

    # ── STEP 6: Score each sentence ──
    sentences = sent_tokenize(text)
    sentence_scores = {}

    for sentence in sentences:
        sentence_words = word_tokenize(sentence.lower())
        score      = 0
        word_count = 0
        for word in sentence_words:
            if word in word_freq:
                score += word_freq[word]
                word_count += 1
        if word_count > 0:
            sentence_scores[sentence] = score / word_count

    # ── STEP 7: Pick top N sentences ──
    summary_sentences = heapq.nlargest(
        num_sentences,
        sentence_scores,
        key=sentence_scores.get
    )

    return ' '.join(summary_sentences)


def display_summary(text, topic="Blog Post", num_sentences=3):
    """Displays original stats and generated summary."""

    original_words = len(text.split())
    summary        = summarize(text, num_sentences)
    summary_words  = len(summary.split())
    compression    = 100 - round((summary_words / original_words) * 100)

    print("=" * 60)
    print(f"📄 ORIGINAL: {topic}")
    print("=" * 60)
    print(f"Words     : {original_words}")
    print(f"Sentences : {len(sent_tokenize(text))}")

    print("\n" + "=" * 60)
    print(f"📝 SUMMARY ({num_sentences} sentences)")
    print("=" * 60)
    print(summary)
    print(f"\n✅ Reduced to  : {summary_words} words")
    print(f"✅ Compression : {compression}% shorter")
    print("=" * 60)

    return summary


# ───────────────────────────────────────────────
# EXAMPLE BLOGS FOR TESTING
# ───────────────────────────────────────────────

blog_python = """
Python is one of the most popular programming languages in the world today.
It was created by Guido van Rossum and first released in 1991. Python is known
for its simple and readable syntax, which makes it an excellent choice for
beginners who are just starting to learn programming. Unlike other programming
languages that use complex syntax, Python uses plain English words which makes
the code easy to understand and write.

Python is widely used in many different fields including web development,
data science, artificial intelligence, machine learning, automation, and
scientific computing. Companies like Google, Facebook, Instagram, Netflix,
and NASA use Python extensively in their projects. The language has become
the primary choice for data scientists and machine learning engineers because
of its powerful libraries like NumPy, Pandas, Scikit-learn, and TensorFlow.

In the field of web development, Python frameworks like Django and Flask have
made it very easy to build powerful web applications quickly. Django is used
by large websites like Instagram and Pinterest. Flask is a lightweight
framework that is perfect for small projects and APIs. Python's versatility
makes it a great choice for both small scripts and large scale applications.

Machine learning and artificial intelligence are among the fastest growing
fields in technology today. Python has become the dominant language in these
fields because of its simplicity and the availability of powerful libraries.
Libraries like Scikit-learn make it easy to implement machine learning
algorithms, while TensorFlow and PyTorch are used for building deep learning
models. Python's role in AI and machine learning will only continue to grow
in the coming years.

The Python community is one of the largest and most supportive programming
communities in the world. There are thousands of free libraries and packages
available through PyPI, the Python Package Index. Whether you are a beginner
or an experienced developer, Python offers something for everyone. Learning
Python is one of the best investments you can make in your programming career.
"""

blog_ai = """
Artificial Intelligence (AI) is one of the most transformative technologies
of the 21st century. It has the potential to revolutionize every industry,
from healthcare to finance to education. AI systems can analyze massive
amounts of data, recognize patterns, and make decisions with minimal human
intervention. Machine learning, a subset of AI, enables computers to learn
from experience without being explicitly programmed.

Deep learning, which is a further subset of machine learning, uses neural
networks with many layers to analyze various factors of data. It has been
particularly successful in image recognition, natural language processing,
and speech recognition. Companies like Google, Microsoft, and Amazon have
heavily invested in AI research and development.

The impact of AI on the job market is a topic of significant debate. While
AI is expected to automate many routine tasks, it is also expected to create
new types of jobs that we cannot yet imagine. The key challenge for society
is to ensure that the benefits of AI are distributed widely and that workers
are given the skills they need to thrive in an AI-powered economy.

In healthcare, AI is being used to diagnose diseases, develop new drugs, and
personalize treatment plans. AI algorithms can analyze medical images with
greater accuracy than human doctors in some cases. In education, AI-powered
systems can provide personalized learning experiences for students, adapting
to their individual needs and learning styles.

The ethical implications of AI are also a major concern. Issues such as
algorithmic bias, privacy, and the potential misuse of AI for surveillance
or autonomous weapons need to be carefully addressed. Governments and
organizations around the world are working to develop ethical guidelines
and regulations for the responsible use of AI.
"""


# ── Run directly ──
if __name__ == "__main__":

    print("\n🔹 EXAMPLE 1 — Python Blog")
    display_summary(blog_python, topic="Python Programming Language", num_sentences=3)

    print("\n\n🔹 EXAMPLE 2 — AI Blog")
    display_summary(blog_ai, topic="Artificial Intelligence", num_sentences=3)
