from logger import logger

def is_question(text):
    """Determine if the text is a question or query relevant to SAT."""
    question_words = ['what', 'why', 'how', 'when', 'where', 'who', 'which', 'is', 'are', 'do', 'does', 'can', 'could']
    sat_keywords = ['sat', 'test', 'math', 'reading', 'writing', 'score', 'practice', 'question']
    
    text_lower = text.lower()
    is_q = any(text_lower.startswith(word) for word in question_words) or text_lower.endswith('?')
    is_sat_related = any(keyword in text_lower for keyword in sat_keywords)
    
    logger.info(f"Text analysis - Is question: {is_q}, SAT related: {is_sat_related}")
    return is_q or is_sat_related