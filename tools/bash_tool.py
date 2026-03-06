from crewai.tools import BaseTool
import subprocess


class BashTool(BaseTool):
    name: str = "run_bash"
    description: str = "Run bash commands in the project workspace"

    def _run(self, command: str) -> str:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            cwd="/Users/modest/projects/ai-devops-lab/workspace/project",
        )

        return result.stdout + result.stderr
