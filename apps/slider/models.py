from django.db import models
from filer.fields.image import FilerImageField


class SliderItem(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name='Название',
    )
    image = FilerImageField(
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='slider_items',
        verbose_name='Изображение',
    )
    order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        verbose_name='Порядок',
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
    )

    class Meta:
        ordering = ['order']
        verbose_name = 'Слайд'
        verbose_name_plural = 'Слайды'

    def __str__(self):
        return self.title
