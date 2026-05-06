# 📝 Blog Summarizer — NLP Project

An NLP-based tool that automatically summarizes long blog posts into short, meaningful summaries using Python and NLTK.

**Author:** Rao Muhammad Raafeh  
**University:** FAST-NUCES, Faisalabad  
**Degree:** BS Software Engineering  

---

## 💡 How It Works

This project uses **Extractive Summarization** — it picks the most important sentences from the original text rather than generating new ones.

```
Input Blog Text (300+ words)
        ↓
Clean & Tokenize Text
        ↓
Remove Stopwords (the, is, at, which...)
        ↓
Calculate Word Frequency
        ↓
Score Each Sentence
        ↓
Pick Top N Sentences
        ↓
Output Summary (3-5 sentences)
```

---

## 📁 Project Structure

```
blog-summarizer/
│
├── summarizer.py            ← Main summarizer script
├── blog_summarizer.ipynb    ← Jupyter notebook with examples
├── requirements.txt         ← Required libraries
└── README.md                ← Project documentation
```

---

## ⚙️ How to Run

### 1. Install Requirements
```bash
pip install -r requirements.txt
```

### 2. Run the Script
```bash
python summarizer.py
```

### 3. Open Jupyter Notebook
```bash
jupyter notebook blog_summarizer.ipynb
```

---

## 🧪 Example

**Input (318 words):**
> Python is one of the most popular programming languages in the world today. It was created by Guido van Rossum and first released in 1991...

**Output Summary (3 sentences ~65 words):**
> Python is widely used in many different fields including web development, data science, artificial intelligence, machine learning, automation, and scientific computing. Machine learning and artificial intelligence are among the fastest growing fields in technology today. Libraries like Scikit-learn make it easy to implement machine learning algorithms...

**Result: 80% compression!** ✅

---

## 📚 Libraries Used

| Library | Purpose |
|---|---|
| **NLTK** | Tokenization, stopwords, sentence splitting |
| **re** | Text cleaning with regular expressions |
| **heapq** | Selecting top N highest scored sentences |

---

## 🧠 NLP Concepts Used

- **Tokenization** — splitting text into words and sentences
- **Stopword Removal** — removing common words like "the", "is", "at"
- **Word Frequency** — counting how often important words appear
- **Sentence Scoring** — ranking sentences by their important word score
- **Extractive Summarization** — selecting best sentences as summary

---

## 📬 Contact

**Rao Muhammad Raafeh**  
📧 muhammadraafeh5@gmail.com  
🔗 linkedin.com/in/muhammad-raafeh
