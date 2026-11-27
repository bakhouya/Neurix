
# ==============================================================================
# Import Django and project modules
# ==============================================================================
from django.contrib import admin
from .models import Service, Sector, Quality, Etape, FAQ, About, Hero
# ==============================================================================


# ==============================================================================
# Catalog Admin
# ==============================================================================
admin.site.register(Service)
admin.site.register(Sector)
admin.site.register(Quality)
admin.site.register(Etape)
admin.site.register(FAQ)
admin.site.register(About)
admin.site.register(Hero)
# ==============================================================================

