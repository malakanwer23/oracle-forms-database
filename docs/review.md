# Reviewing the database design

[Database presentation · 11 pages](https://www.linkedin.com/feed/update/urn:li:activity:7421103539621613568/)

Use one relationship as a thread through the design. Start with its cardinality in the ERD, identify the corresponding key constraints, then follow the data entry path in Oracle Forms.

## Suggested checks for the original implementation

| Scenario | Expected behavior |
| --- | --- |
| Insert a valid parent and child | Both records can be queried after commit |
| Reference a missing parent under an enforced foreign key | Oracle rejects the orphan record |
| Reuse an existing primary key | The insert fails without replacing the original |
| Cancel a pending form edit | A fresh query returns the last committed values |

These are proposed review scenarios. Execution requires the original schema and forms.
