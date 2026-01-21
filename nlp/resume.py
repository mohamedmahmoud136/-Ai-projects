# Import required libraries
import spacy
import PyPDF2
from collections import Counter

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Function to extract text from a PDF file
def extract_pdf_text(pdf_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

# Function to preprocess text
def preprocess(text):
    doc = nlp(text)
    # Lemmatize, convert to lowercase, exclude stop words and non-alphabetic tokens
    tokens = [token.lemma_.lower() for token in doc if token.is_alpha and not token.is_stop]
    return tokens

# Function to extract named entities
def extract_entities(text):
    doc = nlp(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents if ent.label_ in ["PERSON", "ORG", "GPE"]]
    return entities

# Function to classify sentiment based on keywords
def classify_sentiment(text):
    positive_keywords = ["passionate", "excited", "motivated", "excellent", "success"]
    negative_keywords = ["bored", "frustrated", "unhappy", "poor", "failure"]
    
    text = text.lower()
    positive_count = sum(text.count(word) for word in positive_keywords)
    negative_count = sum(text.count(word) for word in negative_keywords)
    
    score = positive_count - negative_count
    if score > 0:
        return "positive"
    elif score < 0:
        return "negative"
    else:
        return "neutral"

# Function to match job category based on tokens
def match_category(tokens):
    # Define job categories and their keywords
    job_categories = {
        "Software Engineer": {"python", "java", "software", "developer", "coding"},
        "Data Analyst": {"sql", "excel", "data", "analysis", "statistics"}
    }
    
    # Score each category based on token matches
    scores = {category: 0 for category in job_categories}
    for category, keywords in job_categories.items():
        scores[category] = sum(1 for token in tokens if token in keywords)
    
    # Return the category with the highest score, or "Unknown" if no matches
    best_category = max(scores, key=scores.get)
    return best_category if scores[best_category] > 0 else "Unknown"

# Function to analyze the resume
def analyze_resume(pdf_path):
    # Extract text from PDF
    text = extract_pdf_text(pdf_path)
    
    # Check for errors in text extraction
    if text.startswith("Error"):
        return {"Error": text}
    
    # Preprocess text for category matching
    tokens = preprocess(text)
    
    # Extract entities
    entities = extract_entities(text)
    
    # Classify sentiment
    sentiment = classify_sentiment(text)
    
    # Match job category
    category = match_category(tokens)
    
    # Return results
    return {
        "Entities": entities,
        "Sentiment": sentiment,
        "Job Category": category
    }

# Example usage
if __name__ == "__main__":
    # Replace with the path to your resume PDF
    pdf_path = "resume.pdf"
    
    # Analyze the resume
    result = analyze_resume(pdf_path)
    
    # Print the result
    print("Resume Analysis Result:")
    print(result)