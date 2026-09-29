#!/usr/bin/env python3

import argparse
import os
from PyPDF2 import PdfWriter


Parser = argparse.ArgumentParser(description='pdf_merge')
Parser.add_argument('files', nargs='+')

args = Parser.parse_args()
print(args.files)

merger = PdfWriter()

for pdfs in args.files:
    merger.append(pdfs)

output = os.path.expanduser('~/Documents/merged-pdf.pdf')

merger.write(output)
merger.close()

check_file = os.path.isfile(output)
if check_file:
    print("Merged successfully.")
