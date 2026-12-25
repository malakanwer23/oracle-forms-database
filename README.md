# Restaurant reservations in Oracle

Over six weeks, our team designed a restaurant database in Oracle SQL and PL/SQL. We built five Oracle Forms screens and worked with more than 100 simulated records.

[![Guide to pages 3–6 of the original presentation, covering the ER diagram, relational schema and SQL examples.](assets/schema-guide.svg)](https://www.linkedin.com/feed/update/urn:li:activity:7421103539621613568/)

[Open the 11-page presentation](https://www.linkedin.com/feed/update/urn:li:activity:7421103539621613568/) · [Schema preview](assets/schema.jpg) · [Review guide](docs/review.md)

## Follow one reservation

The original model covers 15+ entities and 40+ relationships. This **separate teaching example** reduces it to three tables so you can trace a single booking.

![Booking 1 links guest 42 and table 7 at 18:00 in a simplified three-table example.](assets/booking-model.svg)

<details>
<summary><strong>What happens if the guest ID changes to 99?</strong></summary>

Only guest 42 exists in the sample. A reservation for guest 99 fails the foreign key check, even when a table is free.

![An existing customer passes the reference check. A missing customer causes a rejection.](assets/booking-check.svg)

</details>

<details>
<summary><strong>What if a second guest asks for the same table at 18:00?</strong></summary>

A unique constraint on the table and start time blocks an exact duplicate. A booking at 18:15 would pass that check even if the first party was still dining. Detecting overlaps would require a duration or end time.

</details>

## Run the five database checks

```sh
python demo/test_booking.py
```

The [test suite](demo/test_booking.py) creates a fresh in-memory SQLite database from [schema.sql](demo/schema.sql). It checks a successful join, a missing customer, a duplicate booking ID, a table and time collision, and a cancelled edit.

```sql
SELECT display_name, seats
FROM reservation
JOIN customer USING (customer_id)
JOIN dining_table USING (table_id)
WHERE booking_id = 1;
```

The sample returns **Sample guest** and **4 seats**. The tests exercise this companion schema only. The original Oracle scripts and Forms modules are unavailable here.

---

[Malak Anwer](https://github.com/malakanwer23) · [Selected projects](https://github.com/malakanwer23/learning-and-credentials#selected-projects)
