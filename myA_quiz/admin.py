from django.contrib import admin

from .models import mym_Question, mym_Choice

admin.site.register(mym_Question)
admin.site.register(mym_Choice)
