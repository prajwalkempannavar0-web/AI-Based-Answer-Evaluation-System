from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def evaluate_answer(key, student, max_marks):
    emb1 = model.encode(key, convert_to_tensor=True)
    emb2 = model.encode(student, convert_to_tensor=True)

    similarity = util.cos_sim(emb1, emb2).item()
    score = round(similarity * max_marks, 2)

    return similarity, score
