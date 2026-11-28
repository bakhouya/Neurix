


import os
import uuid
from django.db import models
from django.utils import timezone
from django.utils.deconstruct import deconstructible

# =============================================================================
# Dynamic mixin for delete files(pdf, image) from media folder when self object deleted
# =============================================================================
class FileDeleteMixin:
    def delete(self, *args, **kwargs):
        # Store files path before deleted
        file_fields = self._get_file_fields()
        file_paths = {}
        
        for field_name in file_fields:
            field = getattr(self, field_name)
            if field and hasattr(field, 'path'):
                file_paths[field_name] = field.path
        
        # delete item from database
        super().delete(*args, **kwargs)
        
        # delete files from media folder
        for field_name, file_path in file_paths.items():
            self._delete_file(file_path, field_name)
    
    def _get_file_fields(self):
        file_fields = []
        for field in self._meta.fields:
            if isinstance(field, (models.FileField, models.ImageField)):
                file_fields.append(field.name)
        return file_fields
    
    def _delete_file(self, file_path, field_name):
        try:
            if os.path.isfile(file_path):
                os.remove(file_path)
        except Exception as e:
            print(f"Error Delete File {field_name}: {e}")
# =============================================================================


# =============================================================================
# upload_to function dynamic to call in fields (ImageField, FileField)
# =============================================================================
@deconstructible
class UploadTo:
    def __init__(self, folder='uploads'):
        self.folder = folder
    
    def __call__(self, instance, filename):
        ext = filename.split('.')[-1].lower()
        new_filename = f"{uuid.uuid4().hex}.{ext}"
        now = timezone.now()
        path = f"{self.folder}/{now.year}/{now.month}/{now.day}"
        return f"{path}/{new_filename}"

# call self Class UploadTo
def upload_to(folder):
    return UploadTo(folder)
# =============================================================================
