SWYNEX   /   SECURITY ANALYST INTERNSHIP                         TASK 01
LAB ASSET INVENTORY
=======================================================================

Findings
--------
The 24 fictional events refer to three distinct asset IDs. LAB-01 appears
8 times, LAB-02 appears 10 times and LAB-03 appears 6 times. All 24 events
are accounted for. The records do not establish device types or ownership.

Asset_Register.csv contains one row per observed asset. Owner cells remain
blank because neither the event log nor its dictionary identifies owners.
The status column flags this gap. An ownership list keyed by asset ID
would be needed to complete these fields. Service names describe activities
and cannot establish ownership.

Workflow and assumptions
------------------------
1. Use the included CSV copies of the supplied records. The CSV text was
   exported with standard line endings. Keep practice-data.csv unchanged.
2. Review data-dictionary.csv. Each row represents one event. Treat
   event_id as text and asset as an exact identifier. Preserve service,
   severity, event_type and decision in working-copy.csv without changes.
3. Use the three IDs observed in this snapshot as the permitted set for
   this exercise only. Reject empty input and IDs outside this set.
4. Group by asset, count rows per ID and sort by ID. Check the totals
   against the source. Evidence.txt lists the event IDs for each group.

Validation and reproduction
---------------------------
Extract the ZIP. Open a terminal in the extracted folder and run
python inventory.py
Use Python 3.9 or later. No packages or network access are needed.
The script refreshes working-copy.csv, Asset_Register.csv, Evidence.txt
and Validation_Results.csv using the supplied template.

T01 checks the normal input against the manual tally. T02 passes zero rows.
T03 substitutes LAB-99 in a separate in-memory copy of the first record.
Both negative tests pass when the program rejects the input. These checks
verify this snapshot only. They cannot verify who owns the assets.
