import spacy

nlp = spacy.load("en_core_web_sm")

text = "I have experience in Python, Django, AWS and Docker."

doc = nlp(text)

clean_words = []

for token in doc:
    if not token.is_stop and not token.is_punct:
        clean_words.append(token.text)

print(clean_words)