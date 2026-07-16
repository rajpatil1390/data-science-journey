"""
Shared configuration and file paths for the project.
Keeping paths in one place means you only need to update them here
if you ever move the data or rename folders.
"""

import os

# Project root = one level up from this file (src/ -> project root)
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(ROOT_DIR, "data")
DATA_PATH = os.path.join(DATA_DIR, "avocado.csv")

RANDOM_STATE = 42
TEST_SIZE = 0.2

# Columns to drop before modeling (IDs / redundant columns)
DROP_COLUMNS = ["Unnamed: 0", "Date"]

TARGET_COLUMN = "AveragePrice"
