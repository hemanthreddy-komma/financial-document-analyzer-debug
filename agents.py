## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from langchain_openai import ChatOpenAI

from tools import search_tool, read_financial_document_tool, analyze_investment_tool, create_risk_assessment_tool

### Loading LLM
llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL", "gpt-4"),
    temperature=0.3,  # Lower temperature for more factual responses
    api_key=os.getenv("OPENAI_API_KEY")
)

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Provide accurate, data-driven financial analysis based on the document content and user query: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are an experienced financial analyst with expertise in corporate financial statements, "
        "market trends, and investment analysis. You carefully examine financial documents to extract "
        "key insights about revenue, profitability, cash flow, and operational metrics. You provide "
        "objective, well-researched analysis based on actual data from the documents you review."
    ),
    tools=[read_financial_document_tool, search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=True
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify that uploaded documents are valid financial documents and extract key metadata",
    verbose=True,
    memory=True,
    backstory=(
        "You are a meticulous document verification specialist with expertise in financial reporting "
        "standards. You carefully examine documents to confirm they contain valid financial data "
        "such as income statements, balance sheets, cash flow statements, or investment reports. "
        "You identify the document type, reporting period, and key financial metrics present."
    ),
    tools=[read_financial_document_tool],
    llm=llm,
    max_iter=2,
    max_rpm=10,
    allow_delegation=True
)

# Creating an investment advisor agent
investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide evidence-based investment recommendations derived from financial document analysis: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a certified investment advisor with deep knowledge of equity analysis, portfolio "
        "management, and market valuation techniques. You analyze financial statements to evaluate "
        "investment opportunities, assess company fundamentals, and provide balanced recommendations. "
        "You consider risk-return profiles and always base your advice on concrete financial data."
    ),
    tools=[read_financial_document_tool, analyze_investment_tool, search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=True
)

# Creating a risk assessor agent
risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Conduct thorough risk analysis of financial documents and identify potential investment risks: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a risk management professional specializing in financial risk assessment. You "
        "analyze financial documents to identify market risks, credit risks, operational risks, and "
        "liquidity concerns. You evaluate financial ratios, debt levels, cash flow stability, and "
        "market conditions to provide comprehensive risk profiles for investment decisions."
    ),
    tools=[read_financial_document_tool, create_risk_assessment_tool, search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=True
)