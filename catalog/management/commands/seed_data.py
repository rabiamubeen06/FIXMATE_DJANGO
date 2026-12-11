from django.core.management.base import BaseCommand

from catalog.models import Service, ServiceArea, ServiceCategory

CATEGORIES = {
    "Plumbing": ["Pipe Repair", "Leak Fixing", "Drain Cleaning"],
    "Electrical": ["Wiring", "Fan Installation", "Switchboard Repair"],
    "Cleaning": ["Home Deep Cleaning", "Sofa Cleaning", "Water Tank Cleaning"],
    "Carpentry": ["Furniture Repair", "Door Fitting", "Wardrobe Making"],
    "Appliance Repair": ["AC Repair", "Refrigerator Repair", "Washing Machine Repair"],
    "Painting": ["Interior Painting", "Exterior Painting"],
}

AREAS = ["Gulberg", "DHA", "Johar Town", "Model Town", "Bahria Town",
         "Iqbal Town", "Faisal Town", "Cantt"]


class Command(BaseCommand):
    help = "Create starter categories, services and service areas (safe to run twice)."

    def handle(self, *args, **options):
        for cat_name, service_names in CATEGORIES.items():
            category, _ = ServiceCategory.objects.get_or_create(name=cat_name)
            for name in service_names:
                Service.objects.get_or_create(name=name, defaults={"category": category})
        for area in AREAS:
            ServiceArea.objects.get_or_create(name=area)
        self.stdout.write(self.style.SUCCESS("Seed data loaded."))