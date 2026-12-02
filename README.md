# AccuKnox Django Trainee Assignment

## Setup
    pip install django
    python manage.py migrate
    python manage.py runserver

## Django Signals

**Q1: Synchronous or asynchronous?**
Synchronous. Visit `/q1/`: the log shows "receiver finished" before "after send",
and the request takes about 2 seconds because the receiver sleeps for 2 seconds.
`send()` blocks until every receiver returns.

**Q2: Same thread as the caller?**
Yes. Visit `/q2/`: the caller's thread id and the receiver's thread id are equal.

**Q3: Same database transaction as the caller?**
Yes. Visit `/q3/`: an Entry is created inside `transaction.atomic()` and a
`post_save` receiver creates an AuditLog. After forcing a rollback, both counts
are 0, so the receiver's write was rolled back with the caller's.

## Rectangle class
`signals_demo/shapes.py`. Visit `/rectangle/` to see the iteration output.
