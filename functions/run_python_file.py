import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)

        target_directory = os.path.normpath(
            os.path.join(working_directory_abs, file_path)
        )

        valid_target_directory = (
            os.path.commonpath([working_directory_abs, target_directory])
            == working_directory_abs
        )

        if not valid_target_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_directory):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_directory.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_directory]

        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=working_directory_abs,
            timeout=30,
            capture_output=True,
            text=True,
        )

        output = []

        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            output.append("No output produced")

        if result.stdout:
            output.append(f"STDOUT: {result.stdout}")

        if result.stderr:
            output.append(f"STDERR: {result.stderr}")

        report = "\n".join(output)

        return report

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file relative to the working directory",
        "parameters": {
            "required": ["file_path"],
            "type": "object",
            "properties": {
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                        },
                },
                "file_path": {
                    "type": "string",
                    "description": "file path to execute python file, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}