from django.shortcuts import render
import time, threading
from django.db import transaction
from django.http import JsonResponse
from .models import Entry, AuditLog
from .signals import q1_signal, q2_signal
from .shapes import Rectangle

def q1_sync_or_async(request):
    log = ["before send"]
    start = time.time()
    q1_signal.send(sender=None, log=log)
    log.append("after send")
    return JsonResponse({"log": log, "elapsed_seconds": round(time.time() - start, 2)})

def q2_same_thread(request):
    info = {"caller_thread": threading.get_ident()}
    q2_signal.send(sender=None, thread_info=info)
    info["same_thread"] = info["caller_thread"] == info["receiver_thread"]
    return JsonResponse(info)

def q3_same_transaction(request):
    Entry.objects.all().delete()
    AuditLog.objects.all().delete()
    try:
        with transaction.atomic():
            Entry.objects.create(name="test")   # post_save fires, creates AuditLog
            raise Exception("force rollback")
    except Exception:
        pass
    return JsonResponse({
        "entries_in_db": Entry.objects.count(),
        "audit_logs_in_db": AuditLog.objects.count(),
    })

def rectangle_demo(request):
    rect = Rectangle(10, 5)
    return JsonResponse({"iteration": [item for item in rect]})