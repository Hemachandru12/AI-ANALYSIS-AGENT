from google import genai

class TopicAgent:
    def __init__(self, api_key):
        # API Key is passed explicitly during initialization
        self.client = genai.Client(api_key=api_key)
        self.model_id = "gemini-2.0-flash"
        self.master_taxonomy = ["Delivery issue", "Food stale", "Delivery partner rude"]

    def classify_review(self, review_text):
        prompt = f"""
        Act as a Product Analyst. Categorize this review.
        Current Topics: {', '.join(self.master_taxonomy)}
        
        RULES:
        1. If it matches a topic, use it exactly.
        2. If new, create a 3-word category.
        3. Deduplicate: 'impolite driver' -> 'Delivery partner rude'.
        
        Review: "{review_text}"
        Return ONLY the category name.
        """
        try:
            response = self.client.models.generate_content(model=self.model_id, contents=prompt)
            topic = response.text.strip()
            if topic not in self.master_taxonomy:
                self.master_taxonomy.append(topic)
            return topic
        except Exception:
            return "Unclassified"