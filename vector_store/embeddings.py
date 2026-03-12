from langchain_huggingface import HuggingFaceEmbeddings

def get_embeddings_model():
    """
    Initializes the embedding model locally.
    'all-MiniLM-L6-v2' is professional, fast, and runs perfectly on CPU.
    """
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    model_kwargs = {'device': 'cpu'} # Change to 'cuda' if you have an NVIDIA GPU
    encode_kwargs = {'normalize_embeddings': False}
    
    return HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs=model_kwargs,
        encode_kwargs=encode_kwargs
    )