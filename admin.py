from django.contrib import admin
from .models import Equipment, Reservation


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('nume', 'categorie', 'cantitate')
    search_fields = ('nume', 'categorie')
    list_filter = ('categorie',)


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = (
        'student_nume',
        'student_email',
        'echipament',
        'cantitate_rezervata',
        'data_preluare',
        'data_returnare',
        'status'
    )
    list_filter = ('status', 'data_preluare', 'data_returnare')
    search_fields = ('student_nume', 'student_email', 'echipament__nume')
    fields = (
        'student_nume',
        'student_email',
        'echipament',
        'cantitate_rezervata',
        'data_preluare',
        'data_returnare',
        'status',
        'descriere_problema'
    )