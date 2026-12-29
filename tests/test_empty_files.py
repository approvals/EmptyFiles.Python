import os
import shutil
from pathlib import Path

from approvaltests import verify_file
from approvaltests.core.options import Options

from empty_files.empty_files import create_empty_file


def test_create_base_empty_file() -> None:
    verify_file_creation("temp/empty.txt")

def test_create_binary() -> None:
    verify_file_creation("temp/empty.jpg")


def test_create_empty_file_in_nested_directory() -> None:
    verify_file_creation("temp/temp/empty.txt")


def test_sample() -> None:
    clear_temp()
    # begin-snippet: create_empty_jpg
    from empty_files.empty_files import create_empty_file
    create_empty_file("temp/empty.jpg")
    # end-snippet:
    verify_file("temp/empty.jpg", options=Options().for_file.with_extension('.jpg'))


def verify_file_creation(file_name: str) -> None:
    clear_temp()
    create_empty_file(file_name)
    extension = Path(file_name).suffixes[0]

    verify_file(file_name, options=Options().for_file.with_extension(extension))


def clear_temp() -> None:
    if os.path.exists("temp"):
        shutil.rmtree("temp")

