from django.views.generic import ListView, TemplateView

from .models import ServiceCategory


class HomeView(TemplateView):
    template_name = "catalog/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # prefetch_related: one extra query for all services instead of one per category
        context["categories"] = ServiceCategory.objects.prefetch_related("services")[:6]
        return context


class AboutView(TemplateView):
    template_name = "catalog/about.html"


class CategoryListView(ListView):
    template_name = "catalog/categories.html"
    context_object_name = "categories"
    queryset = ServiceCategory.objects.prefetch_related("services")