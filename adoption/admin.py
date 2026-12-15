from django.contrib import admin
from .models import (Adoption, AdoptionHealth, AdoptionApplication, AdoptionDocument, AdoptionFollowUp)

# Register your models here.
admin.site.register(Adoption)
admin.site.register(AdoptionHealth)
admin.site.register(AdoptionApplication)
admin.site.register(AdoptionDocument)
admin.site.register(AdoptionFollowUp)