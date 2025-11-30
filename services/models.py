from django.db import models
import uuid

import uuid
from django.db import models

class Service(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    steps = models.TextField(blank=True)
    documents = models.TextField(blank=True)
    fees = models.CharField(max_length=255, blank=True)
    processing_time = models.CharField(max_length=255, blank=True)
    eligibility = models.TextField(blank=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
