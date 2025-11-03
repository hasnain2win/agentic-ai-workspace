import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage,AIMessage,SystemMessage
# for define state schema
from typing_extensions import TypedDict
from typing import Annotated
from langchain_core.messages import AnyMessage
from langgraph.graph.message import  add_messages
# langgraph with multiple tools
from IPython.display import display,Image
from langgraph.graph import StateGraph,START,END

# load environment variables from .env file
load_dotenv()

os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGSMITH_ENDPOINT"]=os.getenv("LANGSMITH_ENDPOINT")
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_PROJECT"]="myAgent"

class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

# initialize groq llm
model=ChatGroq(model="llama-3.1-8b-instant",temperature=0)

def make_default_graph():
    grap_workflow=StateGraph(State)
    # define start node
    def call_model(state: State):
        return {"messages": [model.invoke(state["messages"])]}
    
    grap_workflow.add_node("agent",call_model)
    grap_workflow.add_edge(START,"agent")
    grap_workflow.add_edge("agent",END)
    my_agent= grap_workflow.compile()
    return my_agent

my_agent=make_default_graph()




