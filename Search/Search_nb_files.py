# THIS CODE SEARCHES FOR KEYWORDS IN MY .NB FILES
# CREATED THIS SINCE THERE ARE TOO MANY FILES 
# AND IT'S IMPOSSIBLE TO REMEMBER THE LOCATIONS
from pathlib import Path
import re

# SEARCH PATH
# search_path = Path(r"D:\Math\13o Paper-Flint")

search_path = Path(r"D:\Math\13o Paper-Flint\A-Simplificada")

# search_path = Path(r"D:\Math\12o Paper-Functional")

pattern = r'''
    {"PolyLog", "[",
    RowBox[{"1", ",",
    SuperscriptBox["\[ExponentialE]", "z"]
'''

# KW 1
pattern1 = r'''
    FractionBox[
  RowBox[{"2", " ", "\[Pi]", " ", "\[ImaginaryI]", " ", "q"}], "a"]]
'''

# KW 2
pattern2 = r'''
    {"2", " ", "\[Pi]", " ", "\[ImaginaryI]", " ", 
    RowBox[{"q", "/", "a"}
'''

pattern1 = 'polylog'
pattern2 = 'coth'

# REMOVE ALL WHITESPACE (spaces, tabs, and line breaks) FROM SEARCH STRING
pattern = re.sub(r'\s+', '', pattern).lower()

pattern1 = re.sub(r'\s+', '', pattern1).lower()
pattern2 = re.sub(r'\s+', '', pattern2).lower()

for file in search_path.rglob("*.nb"):
    if "" in file.name.lower():
        try:
            text = file.read_text(encoding="utf-8", errors="ignore")

            # REMOVE ALL WHITESPACE FROM FILE CONTENT IN MEMORY
            text = re.sub(r'\s+', '', text).lower()

            #if pattern1 in text and pattern2 in text:
            if pattern1 in text and pattern2 in text:    
                print(file)

        except OSError:
            pass