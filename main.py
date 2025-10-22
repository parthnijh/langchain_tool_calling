from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
import requests
import os
from dotenv import load_dotenv
from langchain_core.tools import InjectedToolArg
from typing import Annotated

from langchain_google_genai import ChatGoogleGenerativeAI
#tool create
load_dotenv()
@tool
def get_conversion(base_currency:str,target_currency:str)->float:
    '''This function fetches the currency conversion factor between a given base currency and a target currency'''
    url=f"https://v6.exchangerate-api.com/v6/{os.getenv("EXCHANGE_KEY")}/pair/{base_currency}/{target_currency}"
  
    response=requests.get(url)
    return response.json()
@tool
def convert(base_val:int,conversion_rate:Annotated[float,InjectedToolArg])->float:
    '''given a currency conversion rate this function calculates target currency value from the base currency value'''
    return base_val*conversion_rate

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key=os.getenv("GOOGLE_API_KEY"))
#tool binding
llmwithtools=llm.bind_tools([get_conversion,convert])
messages=[]
query=HumanMessage("What is the conversion factor bw usd and inr?and based on that convert 10usd to inr")
messages.append(query)
ai_message=llmwithtools.invoke(messages)

#tool execution
tm=get_conversion.invoke(ai_message.tool_calls[0])



@tool
def multiply(a: int, b: int) -> int:
  """Given 2 numbers a and b this tool returns their product"""
  return a * b

llm_with_tools = llm.bind_tools([multiply])
print(llm_with_tools.invoke('Hi how are you'))