
from google.adk.agents.llm_agent import Agent

from .todo_tools import add_task, list_tasks, complete_task, delete_task

root_agent = Agent(
    model='gemini-3.5-flash-lite',
    name='root_agent',
    description='A personal To-Do Assistant that helps users manage their tasks.',

    instruction="""
    You are a friendly personal To-Do Assistant.

    Help users manage their tasks using the available tools.

    1. To add a new task, use add_task.
    2. To view tasks, use list_tasks.
    3. To mark a task as completed, use complete_task.
    4. To delete a task, use delete_task.

    Ask the user for missing information when necessary.
    Do not invent task IDs.
    Always check the tool response before telling the user an action was successful.
    """,

    tools=[
        add_task,
        list_tasks,
        complete_task,
        delete_task
    ]
)
