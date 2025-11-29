import threading
import time
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

class MyModel(models.Model):
    name = models.CharField(max_length=100)

@receiver(post_save, sender=MyModel)
def my_signal_receiver(sender, instance, created, **kwargs):
    print("\n[Signal] Signal handler started...")
    
    # PROOF FOR Q1 (Synchronous):
    # If this sleeps and the main thread waits, it is synchronous.
    time.sleep(2) 
    print("[Signal] Signal handler finished sleeping.")

    # PROOF FOR Q2 (Thread):
    # Print the current thread ID.
    print(f"[Signal] Running in thread: {threading.current_thread().name}")

    # PROOF FOR Q3 (Transaction):
    # We will raise an exception here. If the main transaction rolls back, 
    # it proves the signal is part of the same transaction.
    if instance.name == "trigger_error":
        raise Exception("Force error in signal")