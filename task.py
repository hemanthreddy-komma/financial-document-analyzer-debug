## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, read_financial_document_tool, analyze_investment_tool, create_risk_assessment_tool

## Creating a task to analyze financial documents
analyze_financial_document = Task(
    description="""
    Analyze the financial document at {file_path} to answer the user's query: {query}
    
    Your responsibilities:
    1. Read and understand the financial document thoroughly
    2. Extract key financial metrics (revenue, profit, cash flow, etc.)
    3. Identify trends and patterns in the financial data
    4. Provide clear, factual analysis based on the document content
    5. Cite specific numbers and data points from the document
    
    Focus on accuracy and relevance to the user's query.
    """,
    expected_output="""
    A comprehensive financial analysis report containing:
    - Executive summary of key findings
    - Detailed breakdown of financial metrics with specific numbers
    - Trend analysis comparing current and historical data if available
    - Relevant insights that directly address the user's query
    - Clear, professional presentation of findings
    """,
    agent=financial_analyst,
    tools=[read_financial_document_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="""
    Based on the financial document at {file_path}, provide investment analysis for: {query}
    
    Your analysis should include:
    1. Evaluation of the company's financial health
    2. Assessment of profitability and growth trends
    3. Analysis of competitive position if data is available
    4. Specific investment recommendations (buy/hold/sell) with reasoning
    5. Key metrics that support your recommendations (P/E, ROE, margins, etc.)
    
    Base all recommendations on concrete data from the document.
    """,
    expected_output="""
    A detailed investment analysis report including:
    - Investment thesis and recommendation
    - Key financial metrics supporting the recommendation
    - Risk factors and opportunities identified
    - Comparative analysis with industry benchmarks if relevant
    - Clear rationale for investment stance
    """,
    agent=investment_advisor,
    tools=[read_financial_document_tool, analyze_investment_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="""
    Conduct a comprehensive risk assessment of the financial document at {file_path} 
    in response to: {query}
    
    Analyze the following risk factors:
    1. Financial stability (liquidity, solvency, debt levels)
    2. Operational risks (revenue concentration, cost structure)
    3. Market risks (competition, economic sensitivity)
    4. Cash flow risks and working capital concerns
    5. Any red flags or warning signs in the financial statements
    
    Provide specific risk ratings and mitigation suggestions.
    """,
    expected_output="""
    A thorough risk assessment report containing:
    - Overall risk rating (Low/Medium/High) with justification
    - Detailed breakdown of identified risks by category
    - Specific financial ratios and metrics that indicate risk levels
    - Comparison to industry benchmarks where applicable
    - Recommendations for risk monitoring and mitigation
    """,
    agent=risk_assessor,
    tools=[read_financial_document_tool, create_risk_assessment_tool],
    async_execution=False,
)

## Creating a document verification task
verification = Task(
    description="""
    Verify the document at {file_path} is a valid financial document.
    
    Check for:
    1. Document type (10-K, 10-Q, earnings report, etc.)
    2. Reporting entity and period covered
    3. Presence of key financial statements
    4. Data completeness and quality
    
    Confirm the document can be properly analyzed.
    """,
    expected_output="""
    A verification report containing:
    - Document type identification
    - Reporting period and entity
    - List of available financial statements/sections
    - Verification status (Valid/Invalid) with reasons
    - Any data quality concerns
    """,
    agent=verifier,
    tools=[read_financial_document_tool],
    async_execution=False
)