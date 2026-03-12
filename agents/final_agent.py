from langchain_core.prompts import PromptTemplate
from agents.llm_setup import get_local_llm

class FinalAssessmentAgent:
    def __init__(self):
        self.llm = get_local_llm()
        self.template = """
        You are the Head Financial Doctor. 
        Summarize the findings from the Analysis Agent and the Risk Agent into a final report.
        
        ANALYSIS REPORT:
        {analysis_report}
        
        RISK REPORT:
        {risk_report}
        
        FORMAT THE FINAL REPORT AS FOLLOWS:
        - Financial Health Score: [X/100]
        - Top 3 Recommendations:
        - Critical Warnings:
        - Executive Summary:
        """

    def run(self, analysis_report, risk_report):
        prompt = PromptTemplate(
            input_variables=["analysis_report", "risk_report"],
            template=self.template
        )
        chain = prompt | self.llm
        return chain.invoke({"analysis_report": analysis_report, "risk_report": risk_report})
        