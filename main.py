import streamlit as st
import pandas as pd
import os
from concurrent.futures import ThreadPoolExecutor


from document_processing.processor import process_files_parallel
from vector_store.vector_db import VectorStoreManager
from feature_extraction.financial_metrics import FinancialMetrics
from rag.retriever import FinancialRetriever

from agents.analysis_agent import AnalysisAgent
from agents.risk_agent import RiskAgent
from agents.recommendation_agent import RecommendationAgent
from agents.final_agent import FinalAssessmentAgent



st.set_page_config(page_title="Financial Doctor AI", layout="wide", page_icon="🏥")


def run_analysis_agent(metrics, context):
    agent = AnalysisAgent()
    return agent.run(metrics, context)


def run_risk_agent(metrics, context):
    agent = RiskAgent()
    return agent.run(metrics, context)


def main():

    st.sidebar.title("Financial Health AI")
    st.sidebar.markdown("---")
    st.sidebar.info("Upload statements to begin a local AI audit.")

    uploaded_files = st.sidebar.file_uploader(
        "Upload Bank Statements / Financial PDFs",
        type=["pdf", "csv", "xlsx"],
        accept_multiple_files=True
    )

    st.title("Financial Diagnosis Dashboard")

    if not uploaded_files:

        st.warning("Please upload documents in the sidebar to begin analysis.")
        st.info("The system is running locally using LM Studio.")

        return

    st.success(f"{len(uploaded_files)} files uploaded successfully.")

   
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📊 Current Status")
        st.metric(label="Overall Health", value="Pending", delta="Awaiting Analysis")

    with col2:
        st.subheader("Processed Files")
        for file in uploaded_files:
            st.caption(f"{file.name}")

    
    

    if st.button("🚀 Start Deep AI Analysis"):

        # Stage 1: Parallel Document Processing
        with st.status("Stage 1: Parallel Document Processing...", expanded=True) as status:
            processed_data = process_files_parallel(uploaded_files, max_workers=4)
            for item in processed_data:
                st.write(f"✅ Processed: {item['name']} ({len(item['clean_text'])} chars)")
            status.update(label="Document Processing Complete!", state="complete")

        # Stage 2 & 3: Document Chunking & Vector Store Creation
        with st.status("Stage 2 & 3: Chunking & Knowledge Base Creation...", expanded=True) as status:
            v_manager = VectorStoreManager()
            all_texts = [item['clean_text'] for item in processed_data]
            
            st.write("Chunking documents and embedding into FAISS...")
            vector_db = v_manager.create_index(all_texts)
            st.session_state.vector_db = vector_db
            
            st.write("Knowledge Base Ready!")
            status.update(label="Knowledge Base (RAG) Created!", state="complete")

        # Prepare Metrics (Mock for now, but integrated into pipeline)
        metrics = FinancialMetrics.calculate_ratios(
            income=5000,
            expenses=3200,
            debt=1500
        )

        # Stage 4: Parallel Agent Analysis
        with st.status("Stage 4: Parallel AI Analysis...", expanded=True) as status:
            retriever = FinancialRetriever(st.session_state.vector_db)
            
            # Optimized Retrieval Context
            analysis_context = retriever.get_relevant_context(
                "Analyze income sources, monthly subscriptions, and recurring costs.",
                k=4
            )
            risk_context = retriever.get_relevant_context(
                "Search for debt, loans, credit card balances, and financial liabilities.",
                k=4
            )

            with ThreadPoolExecutor(max_workers=2) as executor:
                analysis_future = executor.submit(run_analysis_agent, metrics, analysis_context)
                risk_future = executor.submit(run_risk_agent, metrics, risk_context)

                # Wait for results
                analysis_report = analysis_future.result()
                st.write("📊 Analysis Agent Completed")
                
                risk_report = risk_future.result()
                st.write("⚠️ Risk Agent Completed")

            status.update(label="Parallel Analysis Complete!", state="complete")

        # Stage 5: Recommendation Generation
        with st.status("Stage 5: Generating Recommendations...", expanded=True) as status:
            rec_report = RecommendationAgent().run(analysis_report.content, metrics)
            st.write("💡 Recommendation Agent Completed")
            status.update(label="Recommendations Generated!", state="complete")

        # Stage 6: Final Financial Diagnosis
        with st.spinner("Stage 6: Finalizing Diagnosis..."):
            final_report = FinalAssessmentAgent().run(analysis_report.content, risk_report.content)


        st.divider()
        st.header("🏁 Final Financial Diagnosis")
        st.markdown(final_report.content)

        with st.expander("🔍 View Technical Breakdown"):
            tab1, tab2, tab3 = st.tabs(["Analysis", "Risk Details", "Coaching Tips"])
            with tab1:
                st.write(analysis_report.content)
            with tab2:
                st.write(risk_report.content)
            with tab3:
                st.write(rec_report.content)


if __name__ == "__main__":
    main()
