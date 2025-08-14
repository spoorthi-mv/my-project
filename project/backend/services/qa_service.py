from sentence_transformers import SentenceTransformer, util

embedder = SentenceTransformer('all-MiniLM-L6-v2')

def generate_answer(question, pdf_text):
    sentences = pdf_text.split('.')
    question_emb = embedder.encode(question, convert_to_tensor=True)
    sentence_embs = embedder.encode(sentences, convert_to_tensor=True)
    hits = util.semantic_search(question_emb, sentence_embs, top_k=1)
    if hits and hits[0]:
        best_idx = hits[0][0]['corpus_id']
        answer = sentences[best_idx].strip()
        if answer:
            return answer + "."
    return "Sorry, I could not find an answer."
