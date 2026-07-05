from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate,AIMessagePromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict

class OutputStructure(TypedDict):
    topic1: str 
    topic2: str 
    topic3: str 
    topic4: str 
load_dotenv()
llm=ChatGroq(model_name="llama-3.3-70B-versatile")
structured_llm=llm.with_structured_output(OutputStructure)
#BLog post generator
user_topic1= input("Enter the Crops Name: ")
user_topic2= input("Give me your Problem: ")
chat_prompt=ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("""
    You are an agriculture expert. Help me write their possible cause,preventive measures, treatment suggestion and advice
    about provided topic.
    You must populate the JSON structure using these exact rules:
    topic1: Give the possibe cause.
    topic2: Give the preventive measures.
    topic3: Give the Treatment suggestion.
    topic4: Give general farming advice.                                           
                                                                                                                                                            
    """),
    #HumanMessagePromptTemplate.from_template("Write me a blog about{topic}")
])
prompt=chat_prompt.format_messages(topic=user_topic1)
prompt=chat_prompt.format_messages(topic=user_topic2)
response=structured_llm.invoke(prompt)
#print(response)

print(f"Possible Cause : {response['topic1']}\n")
print(f"Preventive Measure: {response['topic2']}\n")
print(f"Treatment Suggestion: {response['topic3']}\n")
print(f"Farming Advice: {response['topic4']}\n")