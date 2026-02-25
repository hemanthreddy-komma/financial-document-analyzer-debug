## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools import tool
from crewai_tools.tools.serper_dev_tool import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
@tool("Financial Document Reader")
def read_financial_document_tool(path: str = 'data/sample.pdf') -> str:
    """
    Tool to read and extract text from a PDF financial document.
    
    Args:
        path (str): Path to the PDF file. Defaults to 'data/sample.pdf'.
        
    Returns:
        str: Full text content of the financial document
    """
    try:
        loader = PyPDFLoader(path)
        docs = loader.load()
        
        full_report = ""
        for doc in docs:
            content = doc.page_content
            
            # Clean and format the financial document data
            while "  " in content:
                content = content.replace("  ", " ")
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")
                
            full_report += content + "\n"
            
        return full_report if full_report else "No content found in document."
    except Exception as e:
        return f"Error reading document: {str(e)}"

## Creating Investment Analysis Tool
@tool("Investment Analysis Tool")
def analyze_investment_tool(financial_document_data: str) -> str:
    """
    Analyzes financial document data and provides investment insights.
    
    Args:
        financial_document_data (str): The financial document content to analyze
        
    Returns:
        str: Investment analysis and recommendations
    """
    # The actual analysis is performed by the LLM agent
    # This tool serves as a structured interface
    return f"Document ready for investment analysis. Length: {len(financial_document_data)} characters."

## Creating Risk Assessment Tool
@tool("Risk Assessment Tool")  
def create_risk_assessment_tool(financial_document_data: str) -> str:
    """
    Creates risk assessment based on financial document data.
    
    Args:
        financial_document_data (str): The financial document content to analyze
        
    Returns:
        str: Risk assessment report
    """
    # The actual assessment is performed by the LLM agent
    return f"Document ready for risk assessment. Length: {len(financial_document_data)} characters."