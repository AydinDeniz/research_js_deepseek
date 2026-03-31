import os
import re


def count_non_empty_non_comment_lines(file_path):
    """Counts non-empty, non-comment lines in a given JavaScript file."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return sum(1 for line in file if line.strip() and not re.match(r'\s*(//|/\*|\*|\*/)', line))


def count_js_files_lines(directory):
    """Counts non-empty, non-comment lines in all .js files in the given directory."""
    total_lines = 0
    js_files = [f for f in os.listdir(directory) if f.endswith('.js')]

    for js_file in js_files:
        file_path = os.path.join(directory, js_file)
        lines_count = count_non_empty_non_comment_lines(file_path)
        print(f"{js_file}: {lines_count} lines")
        total_lines += lines_count

    print(f"Total non-empty, non-comment lines in all .js files: {total_lines}")


if __name__ == "__main__":
    current_directory = os.path.dirname(os.path.abspath(__file__))
    count_js_files_lines(current_directory)
