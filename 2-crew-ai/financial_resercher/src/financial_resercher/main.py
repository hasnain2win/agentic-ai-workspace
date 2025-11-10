#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from financial_resercher.crew import FinancialResercher

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")
from dotenv import load_dotenv
import os
load_dotenv()
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

def run():
    """
    Run the crew.
    """
    inputs = {
        'company_name': 'Persistent Systems Ltd',
        'current_year': str(datetime.now().year)
    }

    try:
        result=FinancialResercher().crew().kickoff(inputs=inputs)
        print("[bold green]FinancialResercher Result:[/bold green]", result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

if __name__ == "__main__":
    run()