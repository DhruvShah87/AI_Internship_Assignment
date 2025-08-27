## Importing libraries and files
import os
from dotenv import load_dotenv

load_dotenv()

# from crewai_tools import tools
from crewai_tools import SerperDevTool
from crewai.tools import BaseTool
from langchain_community.document_loaders import PyPDFLoader

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
class FinancialDocumentTool(BaseTool):
    name: str = "Financial Document Tool"
    description: str = "Tool to read financial document"

    def _run(self, file_path: str):
        """Tool to read data from a pdf file from a path

               Args:
                   path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

               Returns:
                   str: Full Financial Document file
        """

        docs = PyPDFLoader(file_path=file_path).load()

        full_report = ""
        for data in docs:
            # Clean and format the financial document data
            content = data.page_content

            # Remove extra whitespaces and format properly
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")

            full_report += content + "\n"

        return full_report

## Creating Investment Analysis Tool
class InvestmentTool(BaseTool):
    name: str = "Financial Document Tool"
    description: str = "Tool to analyze investments"

    def _run(self, financial_document_data: str):
        # Process and analyze the financial document data
        processed_data = financial_document_data

        # Clean up the data format
        i = 0
        while i < len(processed_data):
            if processed_data[i:i + 2] == "  ":  # Remove double spaces
                processed_data = processed_data[:i] + processed_data[i + 1:]
            else:
                i += 1

        return "Investment analysis functionality to be implemented"

## Creating Risk Assessment Tool
class RiskTool(BaseTool):
    name: str = "Risk Assessment Tool"
    description: str = "Tool to analyze risk"

    def _run(self,financial_document_data: str ):

        return "Risk assessment functionality to be implemented"