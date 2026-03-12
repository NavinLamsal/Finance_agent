from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter 

class VectorStoreManager:
    def __init__(self):
        # Professional tip: Use a reliable model name (case sensitive)
        self.embedder = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        
        # Reduced chunk size for local LLM context limits (e.g., 2048 or 4096)
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )


    def create_index(self, texts):
        """
        Creates a FAISS index from a list of cleaned texts with batch processing.
        """
        all_chunks = []
        for text in texts:
            chunks = self.text_splitter.split_text(text)
            all_chunks.extend(chunks)
        
        # FAISS.from_texts handles batching internally if the embedder supports it
        vector_db = FAISS.from_texts(all_chunks, self.embedder)
        return vector_db
    
    def save_local(self, vector_db, folder_path="vector_store/db_faiss"):
        vector_db.save_local(folder_path)
        
    def load_local(self, folder_path="vector_store/db_faiss"):
        return FAISS.load_local(
            folder_path, 
            self.embedder, 
            allow_dangerous_deserialization=True
        )
