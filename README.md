# AccuKnox Django Trainee Assessment

## Instructions to Run
1. Install requirements (Django).
2. Run migrations: `python manage.py migrate`
3. Run the custom proof command: 
   `python manage.py run_assessment`

## Topic: Django Signals

### Question 1: Are signals synchronous or asynchronous?
**Answer:** Synchronous.
**Proof:** My code introduces a `time.sleep(2)` inside the signal receiver. The caller waits for this sleep to finish before continuing, resulting in a total execution time > 2 seconds.

### Question 2: Do signals run in the same thread?
**Answer:** Yes.
**Proof:** My code prints the `threading.current_thread().name` in both the caller and the signal receiver. They are identical.

### Question 3: Do signals run in the same transaction?
**Answer:** Yes.
**Proof:** My code opens a transaction and creates an object. The signal receiver forces an exception. The database rolls back the object creation, proving the signal executed within the caller's atomic block.

## Topic: Custom Classes
The `Rectangle` class is located in `signals_app/rectangle.py` and supports iteration yielding length first, then width.
