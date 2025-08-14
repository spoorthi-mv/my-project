import re
from sentence_transformers import SentenceTransformer
import faiss
from transformers import pipeline

# Initialize embedding & QA models
EMBEDDING_MODEL_NAME = "ibm-granite/granite-embedding-125m-english"
QA_MODEL_NAME = "distilbert-base-uncased-distilled-squad"

embed_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
qa_pipeline = pipeline("question-answering", model=QA_MODEL_NAME)

def chunk_text(text, max_words=300):
    sentences = re.split(r'(?<=[.!?]) +', text)
    chunks, chunk, word_count = [], [], 0
    for sentence in sentences:
        wc = len(sentence.split())
        if word_count + wc > max_words and chunk:
            chunks.append(" ".join(chunk))
            chunk, word_count = [], 0
        chunk.append(sentence)
        word_count += wc
    if chunk:
        chunks.append(" ".join(chunk))
    return chunks

def build_faiss_index(chunks):
    embeddings = embed_model.encode(chunks, convert_to_numpy=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return index, embeddings

def generate_answer(question, context):
    if not context.strip():
        return "Sorry, I couldn't find relevant information in the PDF."
    result = qa_pipeline(question=question, context=context)
    return result.get('answer', 'Could not generate an answer.')

def answer_question_from_pdf_text(pdf_text, question, top_k=3):
    chunks = chunk_text(pdf_text)
    if not chunks:
        return "No text found in the PDF."
    index, embeddings = build_faiss_index(chunks)
    question_embedding = embed_model.encode([question], convert_to_numpy=True)
    distances, indices = index.search(question_embedding, top_k)
    context = " ".join([chunks[i] for i in indices[0]])
    return generate_answer(question, context)
