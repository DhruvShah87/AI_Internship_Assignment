## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, risk_assessor, investment_advisor
from tools import search_tool, FinancialDocumentTool

verification = Task(
    description="""Verify whether the provided document is a financial report/document. 
Check for the presence of financial terms, metrics, tables, or sections such as revenue, 
profit/loss, balance sheet, cash flow, or investor updates. 
If these indicators are found, classify it as a financial document; otherwise, 
state that it is not. Avoid making assumptions or hallucinations.""",

    expected_output="""A clear verification result:
- State whether the document is a financial document (Yes/No).
- Provide the reasoning (e.g., contains revenue and earnings data, or lacks financial metrics).
- If financial, briefly summarize the type (e.g., quarterly earnings report, annual report, 
  investor presentation).
- If not financial, clearly explain why it does not qualify.""",
    tools=[FinancialDocumentTool()],
    agent=verifier,
    async_execution=False,
)

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Carefully review and analyze the provided financial report/document in the context of the user’s query: '{query}'. \n\
Extract factual financial metrics such as revenue, profit/loss, margins, cash flow, \n\
debt levels, and future guidance mentioned in the report. \n\
Frame the analysis around answering the query directly, while also providing \n\
supporting financial context. Avoid adding unsupported claims or external assumptions.",

    expected_output="""A query-focused financial analysis that includes:
1. Direct response to the query: '{query}', supported by evidence from the document.
2. Relevant financial highlights (e.g., revenue, net income, margins, cash flow, debt, guidance) tied to the query.
3. Comparison of performance with previous periods, if applicable and relevant to the query.
4. Strengths, opportunities, risks, or uncertainties connected to the query’s focus.
5. If appropriate, a balanced investment-oriented assessment (Buy, Hold, or Sell), 
   with reasoning strictly based on the document and aligned with the query.""",

    agent=financial_analyst,
    async_execution=False,
)


## Creating an investment analysis task
investment_analysis = Task(
    description="Review the provided financial data in the context of the user’s query: '{query}'. \n\
Focus strictly on factual information from the financial report. \n\
Analyze key metrics such as revenue growth, profitability, margins, cash flow, and debt, \n\
but emphasize those most relevant to addressing the query. \n\
Consider both strengths and potential risks, and if the query relates to investment outlook, \n\
provide a balanced recommendation (Buy, Hold, or Sell) with clear justification. \n\
Do not include fabricated numbers, misleading claims, or irrelevant products.",

    expected_output="""A structured response tailored to the query: '{query}', including:
- Direct answer to the query, backed by evidence from the report.
- Key financial highlights most relevant to the query.
- Positive indicators (e.g., revenue growth, strong cash flow, improving margins).
- Risks and challenges (e.g., rising debt, slowing demand, competition, regulatory factors).
- If investment-oriented, a final recommendation (Buy, Hold, or Sell), explained with supporting evidence from the report.
- Clear and concise reasoning that helps users make informed decisions.

Note: The output should remain objective, data-driven, and avoid speculation 
beyond the information available in the report.""",

    agent=investment_advisor,
    async_execution=False,
)



## Creating a risk assessment task
risk_assessment = Task(
    description="""Carefully review the provided financial report/document in the context of the user’s query: '{query}'. 
Identify real financial, operational, strategic, or market-related risks that are most relevant to the query. 
Consider areas such as liquidity, debt, profitability, competition, supply chain, and regulatory environment, 
but emphasize those that directly address the query. 
Provide a balanced overview of short-term and long-term risks, supported strictly by data from the report. 
Avoid exaggeration, speculation, or fabricated concepts.""",

    expected_output="""A structured, query-focused risk assessment that includes:
- Direct response to the query: '{query}', with supporting evidence from the report.
- Financial risks (e.g., declining margins, rising debt, negative cash flow).
- Operational risks (e.g., production delays, supply chain disruptions).
- Market and industry risks (e.g., competition, changing demand, regulatory pressures).
- Strategic risks (e.g., overreliance on a product line, expansion challenges).
- A summary highlighting the most significant risks from the report and 
  their potential impact on performance or investment decisions.

Note: The analysis should remain factual, objective, and strictly based on 
the information available in the financial report.""",

    agent=risk_assessor,
    async_execution=False,
)

