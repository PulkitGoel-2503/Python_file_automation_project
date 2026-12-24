# Python File Automation Project

## Project Overview

This project focuses on automating repetitive CSV file processing tasks using Python. The objective is to reduce manual effort, improve data processing efficiency, and create a structured workflow for handling multiple files.

The automation system monitors input files, identifies new or previously processed files, and performs automated data processing.

## Objectives

- Automate repetitive CSV file processing tasks.
- Identify new and previously processed files.
- Avoid unnecessary duplicate processing.
- Read and process multiple CSV files automatically.
- Reduce manual intervention and improve workflow efficiency.

## Technologies Used

- **Python** – Core programming language.
- **Pandas** – Data reading and manipulation.
- **OS Module** – File and directory management.
- **Datetime** – Date and time handling.
- **Jupyter Notebook / Anaconda** – Development environment.

## Project Structure

```text
Python-File-Automation/
│
├── input/
│   └── CSV Files
│
├── output/
│   └── Processed Files
│
├── main.py
│
├── processed_files.json
│
└── README.md
```

## Key Features

1. **Automated File Detection:** Identifies CSV files available in the input directory.

2. **File Tracking:** Maintains records of previously processed files.

3. **Duplicate Processing Prevention:** Avoids processing files that have already been handled.

4. **Automated Data Reading:** Reads CSV files using Pandas.

5. **Structured Workflow:** Organizes input files, processing operations, and output files into separate directories.

## Workflow

1. Place CSV files inside the input folder.
2. Python scans the input directory.
3. The automation system checks file processing records.
4. New files are identified for processing.
5. Previously processed files are skipped.
6. New data is read and processed.
7. Processed results are saved in the output directory.
8. Processing records are updated.

## Learning Outcomes

Through this project, I have practiced:

- Python file handling.
- Working with CSV datasets.
- Pandas data manipulation.
- Conditional statements and loops.
- Functions and modular programming.
- File tracking and automation logic.
- Building practical automation workflows.

## Project Status

**Phase 1: Completed**

Phase 1 covers the fundamental concepts of Python-based file automation.

**Phase 2: In Progress**

Additional automation capabilities and improvements will be implemented in upcoming phases.

## Author

**Pulkit Goel**

B.Tech – Computer Science Engineering

Interested in Data Analytics, Python Automation, SQL, and Business Intelligence.
