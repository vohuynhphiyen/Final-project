English-Vietnamese Collocation Translation Evaluation
This project analyzes and compares the performance of Google Translate and DeepL in translating English collocations into Vietnamese. The analysis is powered by a custom Python framework to ensure statistical accuracy and objective visualization.

PROJECT OVERVIEW
This project analyzes and compares the performance of Google Translate and DeepL in translating English collocations into Vietnamese. The analysis is powered by a custom Python framework to ensure statistical accuracy and objective visualization.

FOLDER STRUCTURE

main.py: The core Python script used for data processing and visualization.

collocation_dataset.xlsx: The primary dataset containing 150 manually evaluated collocation pairs.

Figure_1.png: Comparative bar chart showing the overall performance of both NMT engines.

Figure_2.png: Gap Analysis chart (Difference Map) highlighting specific performance disparities.

README.txt: Project documentation and instructions.

PREREQUISITES
To execute the source code, ensure you have Python 3.14.2 installed along with the following libraries:

pandas: For high-level data manipulation and Excel integration.

matplotlib: For generating academic-grade figures and charts.

openpyxl: Required as an engine for reading .xlsx files.

Quick Installation:
Open your terminal and run the command:
pip install pandas matplotlib openpyxl

HOW TO RUN

Step 1: Ensure main.py and collocation_dataset.xlsx are located in the same directory.

Step 2: Open your Terminal or Command Prompt in that directory.

Step 3: Run the following command: python main.py

Step 4: Upon successful execution, the script will automatically generate and save Figure_1.png and Figure_2.png in the root folder.

ANALYTICAL METHODOLOGY
The script automates the following workflow:

Data Ingestion: Reading human-evaluated scores from the Excel dataset.

Frequency Normalization: Categorizing results into Correct, Unnatural, and Wrong using the reindex method for statistical consistency.

Statistical Transformation: Calculating percentage distributions to allow a normalized comparison between engines.

Gap Analysis: Calculating the performance difference (DeepL % - Google %) to visualize linguistic strengths and weaknesses through color-coded charts.