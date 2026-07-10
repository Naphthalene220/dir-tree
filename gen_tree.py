import os
import sys
import argparse

EXCLUDE_DIRS = {'node_modules', '__pycache__'}


def should_exclude(name):
    if name.startswith('.'):
        return True
    if name in EXCLUDE_DIRS:
        return True
    return False


def build_tree(root_dir):
    root_name = os.path.basename(root_dir) or root_dir
    lines = [root_name + '/']

    def walk(dir_path, prefix):
        try:
            entries = sorted(os.listdir(dir_path))
        except PermissionError:
            return

        filtered = [e for e in entries if not should_exclude(e)]

        dir_names = []
        file_names = []
        for entry in filtered:
            full_path = os.path.join(dir_path, entry)
            if os.path.isdir(full_path):
                dir_names.append(entry)
            else:
                file_names.append(entry)

        items = dir_names + file_names

        for i, item in enumerate(items):
            is_last = (i == len(items) - 1)
            connector = '└── ' if is_last else '├── '
            suffix = '/' if item in dir_names else ''
            lines.append(prefix + connector + item + suffix)

            if item in dir_names:
                extension = '    ' if is_last else '│   '
                walk(os.path.join(dir_path, item), prefix + extension)

    walk(root_dir, '')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(
        description='Generate a directory file tree and save as tree.txt'
    )
    parser.add_argument(
        'directory',
        nargs='?',
        default='.',
        help='Path to the directory (default: current directory)'
    )
    args = parser.parse_args()

    root_dir = os.path.abspath(args.directory)

    if not os.path.exists(root_dir):
        print(f"Error: Directory '{root_dir}' does not exist.", file=sys.stderr)
        sys.exit(1)

    if not os.path.isdir(root_dir):
        print(f"Error: '{root_dir}' is not a directory.", file=sys.stderr)
        sys.exit(1)

    tree_text = build_tree(root_dir)

    output_path = os.path.join(root_dir, 'tree.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(tree_text)

    print(f'Tree saved to {output_path}')


if __name__ == '__main__':
    main()
