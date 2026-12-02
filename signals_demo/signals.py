import time, threading
from django.db.models.signals import post_save
from django.dispatch import Signal, receiver
from .models import Entry, AuditLog

# One signal per question so the receivers don't interfere
q1_signal = Signal()
q2_signal = Signal()

# Q1: sleeps 2 seconds, so we can see whether the caller waits
@receiver(q1_signal)
def slow_receiver(sender, log, **kwargs):
    log.append("receiver started")
    time.sleep(2)
    log.append("receiver finished")

# Q2: records the receiver's thread id
@receiver(q2_signal)
def thread_receiver(sender, thread_info, **kwargs):
    thread_info["receiver_thread"] = threading.get_ident()

# Q3: creates an AuditLog row whenever an Entry is saved
@receiver(post_save, sender=Entry)
def entry_saved(sender, instance, **kwargs):
    AuditLog.objects.create(message=f"Entry {instance.name} saved")