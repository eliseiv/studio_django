from django.views.generic import TemplateView
from .models import SliderItem


class IndexView(TemplateView):
    template_name = 'slider/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['slides'] = SliderItem.objects.filter(is_active=True).select_related('image')
        return context
