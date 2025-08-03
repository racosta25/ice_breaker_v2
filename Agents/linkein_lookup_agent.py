import os
from dotenv import load_dotenv
from langchain.chains.summarize.map_reduce_prompt import prompt_template

load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor
)
from langchain import hub
from tools.tools import get_profile_url_tavily

def lookup(name:str) ->str:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        temperature=0,

    )
    return "https://www.linkedin.com/in/rafacosta/"

    template = """ given the full name {name_of_person} I want you to get it me a link to their liked profile page.
                            Your answer should contain only a URL"""

    prompt_template=PromptTemplate(
    template=template,input_variables=["name_of_person"],
    )

    tools_for_agent = [
        Tool(
            name="Crawl Google 4 linkedin profile page",
            function=get_profile_url_tavily(),
            description="useful for when you need to get the Linkein Page URL",

        )
]

    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm, tools=tools_for_agent,prompt=react_prompt)
    agent_executor = AgentExecutor(agent=agent,tools=tools_for_agent,verbose=True)

    result = agent_executor.invoke(
        input={"input":prompt_template.format_prompt(name_of_person=name)},
    )

    linked_profile_url = result["output"]
    return  linked_profile_url


if __name__ == "__main__":
    linkedin_url = lookup(name="Rafael Acosta")
    print(linkedin_url)