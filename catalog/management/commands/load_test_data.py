from django.core.management import call_command
from django.core.management.base import BaseCommand

from catalog.models import Category, Product


class Command(BaseCommand):
    """Кастомная команда для загрузки тестовых данных из фикстуры."""

    help = "Удаляет старые данные и загружает тестовые категории и продукты"

    def handle(self, *args, **options):
        self.stdout.write("Удаление существующих данных...")
        Product.objects.all().delete()
        Category.objects.all().delete()

        self.stdout.write("Загрузка данных из фикстуры initial_data...")
        call_command("loaddata", "initial_data")

        self.stdout.write(
            self.style.SUCCESS("Тестовые данные успешно загружены.")
        )
