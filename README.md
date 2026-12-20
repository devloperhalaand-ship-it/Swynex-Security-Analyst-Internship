# Swynex Security Analyst Internship

## Task 01 · Lab asset inventory

[Open the complete Google Drive folder](https://drive.google.com/drive/folders/1Jo4qDKACnPAXGvBbCKJE6qA8CaQ3VyNK) · Google Drive access is required.

The fictional event log contains 24 events across three assets. LAB-01 appears 8 times, LAB-02 appears 10 times and LAB-03 appears 6 times. The source contains no owner information, so the register flags all three owners as unknown.

### Project files

| File | Purpose |
| --- | --- |
| [Asset_Register.csv](https://drive.google.com/file/d/1fD-1c1olpUDYwhd17C1EXVHWMG89Iy5c/view?usp=drive_link) | Asset inventory and event counts |
| [README.txt](https://drive.google.com/file/d/14-hJ03LkDzXvSWHYExO9mgamRQ6Dacib/view?usp=drive_link) | Workflow, assumptions and limitations |
| [Validation_Results.csv](https://drive.google.com/file/d/14Yen96bvETdlwIwzg8CaCMT5mmPiaUFW/view?usp=drive_link) | Expected and observed test outcomes |
| [Evidence.txt](https://drive.google.com/file/d/1Zh-Nr0df-GoEXTsMAgHT8lG8XVbD9eGn/view?usp=drive_link) | Event IDs and test evidence |
| [inventory.py](https://drive.google.com/file/d/1FdejrjTXVEQ50N1JvgJrPKbbeffgzr_p/view?usp=drive_link) | Python inventory script |
| [practice-data.csv](https://drive.google.com/file/d/1swyoOtYp972PcnVwgKFEozkgiODzh12Q/view?usp=drive_link) | Source event log |
| [data-dictionary.csv](https://drive.google.com/file/d/1mxPZwMuCs9ui1-KBVNfTRnUfZcs5gn3o/view?usp=drive_link) | Definitions of the six input fields |
| [validation-template.csv](https://drive.google.com/file/d/16L5ua6Jf4t_PmKFaXiaICSKe7sB1PDx9/view?usp=drive_link) | Blank test template |
| [working-copy.csv](https://drive.google.com/file/d/1DYFVYi5xG49vCq4R7C5P1kLge1JiUrF6/view?usp=drive_link) | Copy of the input used for analysis |

### Reproduce the results

Download the folder, extract it and run `python inventory.py` from the folder containing the CSV files using Python 3.9 or later. The script regenerates the working copy, register, validation results and evidence.

All three tests passed. The script counted the original records, rejected empty input and rejected a synthetic LAB-99 entry in a separate test copy.
