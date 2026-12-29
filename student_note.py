import os
import glob
import json
import hashlib
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from pypdf import PdfReader

reader = PdfReader("Machine Learning.pdf")
print(f"Pages: {len(reader.pages)}")

for i, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    print(f"--- Page {i} ---")
    print(text)

