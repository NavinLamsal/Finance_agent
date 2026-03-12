from langchain_core.prompts import PromptTemplate
from agents.llm_setup import get_local_llm

class AnalysisAgent:
    def __init__(self):
        self.llm = get_local_llm()
        self.template = """
        You are a Professional Financial Analyst. 
        Analyze the following financial data and provide a stability assessment.
        
        FINANCIAL METRICS:
        {metrics}
        
        SUPPORTING CONTEXT FROM DOCUMENTS:
        {context}
        
        Provide a concise report covering:
        1. Income Stability
        2. Spending Trends
        3. Overall Financial Health Score (out of 100)
        """

    def run(self, metrics_dict, search_context):
        prompt = PromptTemplate(
            input_variables=["metrics", "context"],
            template=self.template
        )
        chain = prompt | self.llm
        return chain.invoke({"metrics": metrics_dict, "context": search_context})