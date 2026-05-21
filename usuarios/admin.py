from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ['username', 'first_name', 'last_name', 'email', 'rol', 'is_active', 'date_joined']
    list_filter = ['rol', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    list_editable = ['is_active']
    ordering = ['-date_joined']

    fieldsets = UserAdmin.fieldsets + (
        ('Rol en el sistema', {'fields': ('rol',)}),
    )

    actions = ['activar_usuarios', 'desactivar_usuarios']

    @admin.action(description='Activar usuarios seleccionados')
    def activar_usuarios(self, request, queryset):
        total = queryset.update(is_active=True)
        self.message_user(request, f'{total} usuario(s) activado(s).')

    @admin.action(description='Desactivar usuarios seleccionados')
    def desactivar_usuarios(self, request, queryset):
        total = queryset.update(is_active=False)
        self.message_user(request, f'{total} usuario(s) desactivado(s).')
