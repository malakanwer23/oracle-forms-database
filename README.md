# Restaurant reservations with Oracle Forms

Our four-person team built five Oracle Forms screens for a restaurant database. Over six weeks, we mapped more than 40 relationships, wrote the SQL and PL/SQL, and tested data entry with over 100 simulated records.

[View the project presentation](https://www.linkedin.com/feed/update/urn:li:activity:7421103539621613568/) · [Open the original schema](assets/schema.jpg) · [Review the design](docs/review.md)

The presentation shows the entity relationships on page 3, the relational schema on page 4 and SQL examples on pages 5–6. The original Oracle scripts and Forms modules are unavailable here.

## When can two bookings overlap?

I used a separate [SQLite example](demo/schema.sql) to test one rule. Each reservation must have a unique combination of table and start time.

![Table 7 accepts the first 18:00 booking, rejects another at 18:00 and accepts one at 18:15.](assets/booking-times.svg)

**The 18:15 booking goes through even if the first party is still seated.** The database stores only the start time. To detect overlaps, it would need an end time or a duration and a check against existing reservations.

### Run the example

From the repository root, run the [five tests](demo/test_booking.py) with Python 3. They use an in-memory database and require no additional packages.

```sh
python demo/test_booking.py
```

The tests cover a valid booking, a missing customer, a duplicate booking ID, an identical time slot and a cancelled edit.

<details>
<summary>Reproduce the three attempts in SQLite</summary>

Load [schema.sql](demo/schema.sql) into a fresh SQLite session. Run each statement separately so you can continue after the expected error.

```sql
-- Booking ID, customer ID, table ID, start time
INSERT INTO reservation VALUES (1, 42, 7, '2026-01-12 18:00');
INSERT INTO reservation VALUES (2, 42, 7, '2026-01-12 18:00'); -- UNIQUE constraint failed
INSERT INTO reservation VALUES (3, 42, 7, '2026-01-12 18:15');

SELECT booking_id, starts_at
FROM reservation
WHERE table_id = 7
ORDER BY starts_at;
```

The query returns bookings 1 and 3.

</details>
