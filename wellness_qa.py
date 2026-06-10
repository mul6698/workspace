# Import required modules
from langchain.chat_models import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import openai

# Set API key and base
openai.api_key = "sk-proj-UCf7Gh3PqXa2ZLm4Rt6Yw8Nv0Bd5Kj1HrQeCsuTuVoMiXpAzEnLbYcDgFksjWhUoP1RaA"
openai.api_base = "https://www.ucertify.com/custom/openai/v1"

# Create output parser
output_parser = StrOutputParser()

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
 ("system", "You are a world recognized wellness expert, especially in cardio activities."),
 ("user", "{input}")
])

# Initialize the LLM
llm = ChatOpenAI(
 model_name="gpt-3.5-turbo",
 openai_api_key=openai.api_key,
 openai_api_base=openai.api_base,
 temperature=0
)

# Create the chain
chain = prompt | llm | output_parser

# Invoke the chain
output = chain.invoke({
 "input": "What are the benefits of walking a mile a day?"
})

# Print output
print("\nGenerated Response:\n")
print(output)