from django.core.management.base import BaseCommand
import threading
import time
from django.db import transaction
from signals_app.models import MyModel
from signals_app.rectangle import Rectangle

class Command(BaseCommand):
    help = 'Runs the AccuKnox assessment proofs'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('=== STARTING ACCUKNOX ASSESSMENT ==='))

        # --- SIGNAL QUESTION 1 & 2 ---
        self.stdout.write(self.style.WARNING('\n--- Testing Signals (Sync & Threads) ---'))
        start_time = time.time()
        self.stdout.write(f"Caller Thread: {threading.current_thread().name}")
        
        # Trigger Signal
        MyModel.objects.create(name="test_signal")
        
        duration = time.time() - start_time
        self.stdout.write(f"Total execution time: {duration:.2f}s")
        if duration >= 2:
            self.stdout.write(self.style.SUCCESS("CONCLUSION: Signal is SYNCHRONOUS (Execution waited for signal sleep)"))
        
        # --- SIGNAL QUESTION 3 ---
        self.stdout.write(self.style.WARNING('\n--- Testing Signals (Transactions) ---'))
        initial_count = MyModel.objects.count()
        try:
            with transaction.atomic():
                self.stdout.write("Creating object inside transaction...")
                MyModel.objects.create(name="trigger_error") # This triggers the exception in models.py
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Exception Caught: {e}"))
        
        final_count = MyModel.objects.count()
        if final_count == initial_count:
            self.stdout.write(self.style.SUCCESS("CONCLUSION: Signal is in SAME TRANSACTION (Object creation rolled back)"))

        # --- RECTANGLE CLASS ---
        self.stdout.write(self.style.WARNING('\n--- Testing Custom Rectangle Class ---'))
        rect = Rectangle(10, 5)
        results = list(rect)
        self.stdout.write(f"Iteration Output: {results}")
        
        if results == [{'length': 10}, {'width': 5}]:
             self.stdout.write(self.style.SUCCESS("CONCLUSION: Rectangle class iteration is correct."))

        self.stdout.write(self.style.SUCCESS('\n=== ASSESSMENT COMPLETE ==='))