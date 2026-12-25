# Restaurant reservations in Oracle

What should happen if someone tries to save a booking for a customer who doesn’t exist?

Over six weeks, our team designed a restaurant reservation system in **Oracle SQL and PL/SQL**, then built five Oracle Forms screens to work with more than 100 simulated records.

**[View the 11-page presentation](https://www.linkedin.com/feed/update/urn:li:activity:7421103539621613568/)** · [Review the test scenarios](docs/review.md)

## From a booking to a database constraint

| Schema preview | Presentation guide |
| --- | --- |
| [![Oracle database schema, page 4](assets/schema.jpg)](https://www.linkedin.com/feed/update/urn:li:activity:7421103539621613568/) | **Page 3** The entity relationship diagram maps 15+ entities and 40+ relationships in draw.io.<br><br>**Page 4** Follow a relationship from the diagram to the key columns that connect the tables.<br><br>**Pages 5–6** Selected SQL statements illustrate how we defined the tables and worked with the data. We wrote over 200 DDL and DML statements across the project. |

For the booking example, a foreign key from a reservation to a customer would reject an unknown customer ID. The review guide describes how to test that rule, duplicate keys and cancelled edits.

This [team project](https://www.linkedin.com/in/malak-anwer/details/projects/) is documented here through the presentation and review notes. The SQL scripts and Oracle Forms modules aren’t included.

---

[Malak Anwer](https://github.com/malakanwer23) · [Selected projects](https://github.com/malakanwer23/learning-and-credentials#selected-projects)
