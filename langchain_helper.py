from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
import os

# Prefer environment variable; fallback to optional secret_key.py if present
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    try:
        from secret_key import openapi_key as api_key  # type: ignore
    except Exception:
        api_key = None

if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Set the env var or add openapi_key in secret_key.py"
    )

os.environ["OPENAI_API_KEY"] = api_key

# Use chat model wrapper compatible with latest LangChain
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

def generate_resturant_name_and_menu(cuisine):
    prompt_template_name=PromptTemplate(
        input_variables=["cuisine"],
        template="I want to open a resturant for {cuisine} food. Suggest a fancy name for this resturant."
    )
    name_chain=LLMChain(llm=llm,prompt=prompt_template_name, output_key="resturant_name")

    prompt_template_items=PromptTemplate(
        input_variables=["resturant_name"],
        template="Suggest a menu for {resturant_name} resturant."
    )
    menu_chain=LLMChain(llm=llm,prompt=prompt_template_items, output_key="menu_items")

    chain=SequentialChain(chains=[name_chain,menu_chain], input_variables=["cuisine"], output_variables=["resturant_name","menu_items"])
    # Invoke with input dict; returns a dict with both outputs
    return chain.invoke({"cuisine": cuisine})


