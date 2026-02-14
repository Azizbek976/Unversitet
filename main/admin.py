from django.contrib import admin

from . models import *

class YonalishJazzmin(admin.ModelAdmin):
    list_display = ("nom" , 'aktiv')

class FanJazzmin(admin.ModelAdmin):
    list_display = ("nom" , "asosiy" , 'yonalish')
    model = Fan
    extra = 5

class UstozJazzmin(admin.ModelAdmin):
    list_display = ("ism" , "yosh" , "jins" , "daraja" , "fan")
    list_display_links = ("ism" ,)
    list_filter = ("daraja" , )
    search_fields = ("yosh" , )
    search_help_text = "Yoshni kiriting"
    list_per_page = 5

class UstozInline(admin.StackedInline):
    model = Ustoz
    extra = 5

class FanUstozInline(admin.ModelAdmin):
    list_display = ("nom" , "asosiy" , "yonalish")
    list_filter = ("yonalish" ,)
    inlines = (UstozInline , )

admin.site.register(Yonalish , YonalishJazzmin)
admin.site.register(Ustoz , UstozJazzmin)
admin.site.register(Fan , FanUstozInline)
