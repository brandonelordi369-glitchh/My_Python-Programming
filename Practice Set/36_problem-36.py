# Write a Python command-line tool that takes a folder name and prints the total size of all files inside it. 

#!/usr/bin/env python3

import argparse
import os


def directory_size(directory):
    total_size = 0

    for root, _, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)

            try:
                total_size += os.path.getsize(filepath)
            except OSError:
                # Ignore files that cannot be accessed
                pass

    return total_size


parser = argparse.ArgumentParser(
    description="Calculate the total size of all files in a directory."
)
parser.add_argument("directory", help="Path to the directory")

args = parser.parse_args()

if not os.path.isdir(args.directory):
    parser.error(f"Not a directory: {args.directory}")

total_bytes = directory_size(args.directory)

print(f"{total_bytes} bytes")


####################################################################################3
# import argparse
# import os


# Parser = argparse.ArgumentParser(description= "directory_Size")
# Parser.add_argument("directory")

# args = Parser.parse_args()

# print(os.path.getsize(args.directory))
