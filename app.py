from extractor import extract_skills

with open("data/transcript.txt", "r") as file:
    transcript = file.read()

print("Transcript:", transcript)

skills = extract_skills(transcript)

print("Skills:", skills)