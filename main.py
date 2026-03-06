from crewai import Agent, Task, Crew, LLM
from tools.bash_tool import BashTool
from tools.file_tools import ReadFileTool, WriteFileTool, ListFilesTool

llm = LLM(model="ollama/qwen2.5:7b", base_url="http://localhost:11434")

bash_tool = BashTool()
read_file = ReadFileTool()
write_file = WriteFileTool()
list_files = ListFilesTool()

executor = Agent(
    role="Software Engineer",
    goal="Complete development tasks",
    backstory="Expert Python developer",
    tools=[bash_tool, read_file, write_file, list_files],
    llm=llm,
    verbose=True,
)

task = Task(
    description="""
User request:

Add /health endpoint to the API.

Project path: /Users/modest/projects/ai-devops-lab/workspace/project
Modify files if needed.
""",
    expected_output="The API contains a new /health endpoint that returns status ok.",
    agent=executor,
)

crew = Crew(agents=[executor], tasks=[task])

result = crew.kickoff()

print(result)
