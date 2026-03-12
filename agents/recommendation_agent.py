from langchain_core.prompts import PromptTemplate
from agents.llm_setup import get_local_llm

class RecommendationAgent:
    def __init__(self):
        self.llm = get_local_llm()
        self.template = """
        You are a Financial Coach. Based on the analysis provided, give 3-5 specific, 
        actionable steps to improve the user's financial health.
        
        ANALYSIS: {analysis}
        METRICS: {metrics}
        
        Provide advice on:
        - Debt reduction
        - Savings growth
        - Spending cuts
        """

    def run(self, analysis, metrics):
        prompt = PromptTemplate(input_variables=["analysis", "metrics"], template=self.template)
        chain = prompt | self.llm
        return chain.invoke({"analysis": analysis, "metrics": metrics})