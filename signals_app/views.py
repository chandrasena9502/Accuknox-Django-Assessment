import threading
import time
from django.http import HttpResponse
from django.db import transaction
from .models import MyModel

def test_signals(request):
    print("\n--- TEST START ---")
    
    # 1. TEST SYNCHRONOUS & THREADING
    start_time = time.time()
    print(f"[Caller] Current Thread: {threading.current_thread().name}")
    
    # This save triggers the signal
    MyModel.objects.create(name="test_sync") 
    
    end_time = time.time()
    duration = end_time - start_time
    
    print(f"[Caller] Total time taken: {duration:.2f} seconds")
    # CONCLUSION Q1: If duration > 2 seconds, the signal blocked the execution (Sync).
    # CONCLUSION Q2: If [Signal] Thread name matches [Caller] Thread name, it's the same thread.

    # 2. TEST TRANSACTION
    print("\n--- TRANSACTION TEST ---")
    initial_count = MyModel.objects.count()
    try:
        with transaction.atomic():
            # We create an object, but the signal raises an Exception
            MyModel.objects.create(name="trigger_error")
    except Exception as e:
        print(f"[Caller] Caught exception: {e}")
    
    final_count = MyModel.objects.count()
    print(f"[Caller] Object count difference: {final_count - initial_count}")
    # CONCLUSION Q3: If difference is 0, the object creation was rolled back 
    # because the signal failed within the same transaction.

    return HttpResponse("Check your terminal for proofs.")