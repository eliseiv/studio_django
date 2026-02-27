from django.contrib import admin
from django.utils.html import format_html
from adminsortable2.admin import SortableAdminMixin
from .models import SliderItem


@admin.register(SliderItem)
class SliderItemAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ('order', 'image_preview', 'title', 'is_active', 'created_at')
    list_display_links = ('title',)
    list_editable = ('is_active',)
    list_filter = ('is_active',)
    search_fields = ('title',)
    readonly_fields = ('image_preview_large', 'created_at')
    fieldsets = (
        ('Основное', {
            'fields': ('title', 'image', 'image_preview_large', 'is_active'),
        }),
        ('Служебное', {
            'fields': ('created_at',),
            'classes': ('collapse',),
        }),
    )

    @admin.display(description='Превью')
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:60px; width:80px; object-fit:cover; border-radius:4px;" />',
                obj.image.url,
            )
        return '—'

    @admin.display(description='Предпросмотр изображения')
    def image_preview_large(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:300px; max-width:600px; object-fit:contain;" />',
                obj.image.url,
            )
        return '—'
