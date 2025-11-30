import csv
from django.core.management.base import BaseCommand
from services.models import Service

class Command(BaseCommand):
    help = "Import government services from a CSV file"

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str, help="Path to your CSV file")

    def handle(self, *args, **options):
        csv_file = options["csv_file"]

        try:
            with open(csv_file, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    Service.objects.create(
                        name=row.get("name", ""),
                        category=row.get("category", ""),
                        description=row.get("description", ""),
                        steps=row.get("steps", ""),
                        documents=row.get("documents", ""),
                        fees=row.get("fees", ""),
                        processing_time=row.get("processing_time", ""),
                        eligibility=row.get("eligibility", "")
                    )

            self.stdout.write(self.style.SUCCESS("CSV import completed successfully!"))

        except FileNotFoundError:
            self.stdout.write(self.style.ERROR("CSV file not found."))
