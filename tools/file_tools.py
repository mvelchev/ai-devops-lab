from crewai.tools import BaseTool
import os


WORKSPACE = os.path.abspath("./workspace/project")


class ReadFileTool(BaseTool):
    name: str = "read_file"
    description: str = "Read a file from the project workspace"

    def _run(self, path: str) -> str:
        file_path = os.path.join(WORKSPACE, path)

        with open(file_path, "r") as f:
            return f.read()


class WriteFileTool(BaseTool):
    name: str = "write_file"
    description: str = "Write content to a file"

    def _run(self, path: str, content: str) -> str:
        file_path = os.path.join(WORKSPACE, path)

        with open(file_path, "w") as f:
            f.write(content)

        return f"File {path} written successfully"


class ListFilesTool(BaseTool):
    name: str = "list_files"
    description: str = "List files in the project workspace"

    def _run(self, path: str = ".") -> str:
        dir_path = os.path.join(WORKSPACE, path)

        return "\n".join(os.listdir(dir_path))
