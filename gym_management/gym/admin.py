from django.contrib import admin

from .models import Members, Membership


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ("name", "duration_months", "price")
    search_fields = ("name",)


@admin.register(Members)
class MembersAdmin(admin.ModelAdmin):
    list_display = ("name", "age", "city", "membership")
    list_filter = ("membership", "city")
    search_fields = ("name", "city")
