import requests
from langchain_ollama import ChatOllama
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from sentence_transformers import SentenceTransformer

class OllamaChatBot:
    def __init__(self):
        self.api_url = "https://db-term-project-838448ac7a11.herokuapp.com/api/chatbot/query"
        self.model = SentenceTransformer("all-mpnet-base-v2")
        self.prompt = PromptTemplate(
            template="""You are an assistant for a sports tracking app.
            Answer questions about exercises, training, sports regiments, teams, athletes, and related topics.
            Use the following documents to answer the question.
            If you don't know the answer, say so instead of making up information.
            Use five sentences maximum and keep the answer concise:
            
            Documents: {documents}
            Question: {question}
            
            Answer:
            """,
            input_variables=["question", "documents"],
        )
        
        self.llm = ChatOllama(
            model="llama3.2",
            temperature=0,
        )
        
        self.rag_chain = self.prompt | self.llm | StrOutputParser()
    
    def chat(self, question):
        try:
            embedding = self.model.encode(question).tolist()
            
            response = requests.post(
                self.api_url,
                json={
                    "question": question,
                    "embedding": embedding
                }
            )

            if response.status_code != 200:
                print(f"API error: {response.status_code}")
                return "Sorry, I couldn't retrieve the information needed to answer your question."


            api_response = response.json()
            
            context = api_response[0]["context"]
            
            if not context:
                context = []
                
            documents = "\n".join(str(c) for c in context)
            
            # Generate answer using LLM
            if documents.strip():
                answer = self.rag_chain.invoke({
                    "question": question,
                    "documents": documents
                })
                return answer
            else:
                return "I don't have enough information to answer that question about sports or exercises."
                
        except Exception as e:
            print(f"Error in chat: {e}")
            import traceback
            traceback.print_exc()
            return f"Sorry, I encountered an error processing your question: {str(e)}"