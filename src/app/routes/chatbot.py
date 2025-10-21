from flask import Blueprint, request, jsonify
from app.handlers.chatbot import ChatbotHandler

# Flask endpoint for the chatbot
chatbot_route = Blueprint('chatbot', __name__)

@chatbot_route.route('/api/chatbot/query', methods=['POST'])
def chat():
    """Endpoint to handle chatbot queries"""
    response = ChatbotHandler().handle_query(request.json)
    return jsonify(response)
