from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.agents.models import ListSortOrder
from dotenv import load_dotenv
import os

load_dotenv()

project = AIProjectClient(
    credential=DefaultAzureCredential(),
    endpoint=os.getenv("PROJECT_ENDPOINT")
)

agent = project.agents.get_agent(os.getenv("AGENT_ID"))

thread = project.agents.threads.create()
print(f"Created thread, ID: {thread.id}")


while True:
    path = input("Enter the file path of the resume (or 'exit' to quit): ")
    if path.lower() == 'exit':
        break
    message = project.agents.messages.create(
        thread_id=thread.id,
        role="user",
        content=f"Extract structured content from the resume. URL: {path}",
    )  

    run = project.agents.runs.create_and_process(
    thread_id=thread.id,
    agent_id=agent.id)

    if run.status == "failed":
        print(f"Run failed: {run.last_error}")
    else:
        messages = project.agents.messages.list(thread_id=thread.id, order=ListSortOrder.ASCENDING)

        for message in messages:
            if message.text_messages:
                print(f"{message.role}: {message.text_messages[-1].text.value}")
    
