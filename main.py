from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import asyncio

from crewai import Crew, Process
from agents import verifier, financial_analyst, risk_assessor, investment_advisor
from task import analyze_financial_document, verification, risk_assessment, investment_analysis

app = FastAPI(title="Financial Document Analyzer")

def run_crew(query: str, file_path: str, agent, task):
    """To run the whole crew"""
    financial_crew = Crew(
        agents=[verifier, agent],
        tasks=[verification, task],
        process=Process.sequential,
    )
    
    result = financial_crew.kickoff({'query': query, 'file_path': file_path})
    return result

async def write_file(file):
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"

    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)

        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")

    return file_path

def cleanup(file_path):
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
        except:
            pass  # Ignore cleanup errors

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    #file_path = ""
    """Analyze financial document and provide comprehensive investment recommendations"""
    file_id = str(uuid.uuid4())

    try:
        file_path = await write_file(file)

        # Validate query
        if query=="" or query is None:
            query = "Analyze this financial document for investment insights"
            
        # Process the financial document with all analysts
        response = run_crew(query=query.strip(), file_path=file_path, agent=financial_analyst, task=analyze_financial_document)
        
        return {
            "status": "success",
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")
    
    finally:
        cleanup(file_path)


@app.post("/advice")
async def advice(
        file: UploadFile = File(...),
        query: str = Form(default="Review the financial document in detail and provide structured investment advice, including potential opportunities, risks, and a recommended course of action.")
):
     file_path = ""
     try:
        file_path = await write_file(file)

        # Validate query
        if query == "" or query is None:
            query = "Review the financial document in detail and provide structured investment advice, including potential opportunities, risks, and a recommended course of action."

        # Process the financial document with all analysts
        response = run_crew(query=query.strip(), file_path=file_path, agent=investment_advisor, task=investment_analysis)

        return {
            "status": "success",
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename
        }

     except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")

     finally:
        cleanup(file_path)

@app.post("/assess")
async def assess(
        file: UploadFile = File(...),
        query: str = Form(default="Based on the information provided in the financial document, analyze and assess the potential risks that may impact financial stability or decision-making.")
):
     file_path = ""
     try:
        file_path = await write_file(file)

        # Validate query
        if query == "" or query is None:
            query = "Based on the information provided in the financial document, analyze and assess the potential risks that may impact financial stability or decision-making."

        # Process the financial document with all analysts
        response = run_crew(query=query.strip(), file_path=file_path, agent=risk_assessor, task=risk_assessment)

        return {
            "status": "success",
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename
        }

     except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")

     finally:
        cleanup(file_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)