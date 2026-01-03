import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(
            args=command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output_parts = []
        if completed_process.returncode != 0:
            output_parts.append(
                f"Process exited with code {completed_process.returncode}"
            )
        if completed_process.stdout != "":
            output_parts.append(f"STDOUT: {completed_process.stdout}")
        if completed_process.stderr != "":
            output_parts.append(f"STDERR: {completed_process.stderr}")
        if completed_process.stdout == "" and completed_process.stderr == "":
            output_parts.append("No output produced")
        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: {e}"


# schema
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified python file, relative to the working directory. Captures STDOUT and STDERR of subprocess if present.",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of optional string arguments to pass to the Python File. Default is None.",
                items=types.Schema(
                    type=types.Type.STRING, description="A single argument as a string."
                ),
            ),
        },
    ),
)
