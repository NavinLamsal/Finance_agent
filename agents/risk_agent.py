from langchain_core.prompts import PromptTemplate
from agents.llm_setup import get_local_llm

class RiskAgent:
    def __init__(self):
        self.llm = get_local_llm()
        self.template = """
        You are a Financial Risk Auditor. 
        Your goal is to identify red flags and calculate a Bankruptcy Risk Score.
        
        METRICS:
        {metrics}
        
        RETRIEVED DATA:
        {context}
        
        Evaluate the following:
        1. Debt Sustainability: Is the debt-to-income ratio dangerous?
        2. Emergency Fund Gap: How many months of 'burn rate' can they survive?
        3. Bankruptcy Risk Score: (Low, Medium, or High) with a percentage.
        4. Key Red Flags: List any anomalies or high-risk spending.
        """

    def run(self, metrics_dict, search_context):
        prompt = PromptTemplate(
            input_variables=["metrics", "context"],
            template=self.template
        )
        chain = prompt | self.llm
        return chain.invoke({"metrics": metrics_dict, "context": search_context})
        