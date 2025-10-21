from app.dao.ChatBotDAO import ChatBotDAO

class ChatbotHandler:
    def __init__(self):
        self.dao = ChatBotDAO(local=False)

    def handle_query(self, data):
        """Handle the chatbot query using pre-computed embeddings from client"""
        try:
            if not data or 'embedding' not in data or 'question' not in data:
                return {"error": "Missing required parameters (embedding and/or question)"}, 400

            question = data['question']
            embedding = data['embedding']  
            
            fragments = self.dao.getFragments(str(embedding))
            
            context_fragments = [fragment[1] for fragment in fragments]
            
            return {
                "question": question,
                "context": context_fragments
            }, 200
            
        except Exception as e:
            print(f"Error in chatbot handler: {e}")
            return {"error": "Server error processing chatbot query"}, 500