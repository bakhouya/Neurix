


# ==============================================================================
# Import necessary modules and libraries 
# uuid for generating unique indentifiers
# models from djnago.db for creating database models
# ==============================================================================
import uuid
from django.db import models
# ==============================================================================
# 
# 
# ==============================================================================
# BaseModel: An abstract base model that provides common fields for all models
# ==============================================================================
class BaseModel(models.Model):
    # id: A unique indentifier for each model instance, generated using uuid4
    id         = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # created at & updated at: timestamps for when the model instance was created and last updated
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
# ==============================================================================
