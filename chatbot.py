import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("faq_data.json", "r") as file:
    data = json.load(file)

questions = [item["question"] for item in data]

vectorizer = TfidfVectorizer(stop_words='english')
question_vectors = vectorizer.fit_transform(questions)

def get_response(user_input):
    user_vector = vectorizer.transform([user_input])

    similarity = cosine_similarity(user_vector, question_vectors)

    best_match = similarity.argmax()

    if similarity[0][best_match] > 0.5:
        return data[best_match]["answer"]

    return "Sorry, I don't understand your question."