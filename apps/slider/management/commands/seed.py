"""
Management-команда seed.
Создаёт пользователя root/root и добавляет фотографии 1–10 из папки img/.
Выполняется единожды: повторный запуск пропускается, если root уже существует.
"""
import os
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files import File as DjangoFile
from django.core.management.base import BaseCommand

from filer.models import Image as FilerImage

from apps.slider.models import SliderItem


User = get_user_model()
IMG_DIR = Path(settings.BASE_DIR) / "img"
SEED_MARKER = "seed_applied"


class Command(BaseCommand):
    help = (
        "Создаёт пользователя root/root и добавляет фото 1–10 из папки img/. "
        "Выполняется единожды."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            action="store_true",
            help="Принудительно выполнить seed (игнорировать проверку)",
        )

    def handle(self, *args, **options):
        force = options["force"]

        if not force and User.objects.filter(username="root").exists():
            self.stdout.write(
                self.style.WARNING(
                    "Seed уже применён (пользователь root существует). "
                    "Для повторного запуска используйте --force."
                )
            )
            return

        if not IMG_DIR.is_dir():
            self.stderr.write(
                self.style.ERROR(
                    f"Папка {IMG_DIR} не найдена. Создайте её и добавьте файлы 1.jpeg, 2.jpeg, ..."
                )
            )
            return

        user, created = User.objects.get_or_create(
            username="root",
            defaults={
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if created:
            user.set_password("root")
            user.save()
            self.stdout.write(self.style.SUCCESS("Создан пользователь root с паролем root."))
        elif force:
            self.stdout.write("Пользователь root уже существует.")

        created_count = 0
        for n in range(1, 11):
            filename = f"{n}.jpeg"
            filepath = IMG_DIR / filename

            if not filepath.exists():
                if options["verbosity"] >= 2:
                    self.stdout.write(f"  Пропуск {filename} — файл не найден.")
                continue

            if SliderItem.objects.filter(title=f"Фото {n}").exists():
                if options["verbosity"] >= 2:
                    self.stdout.write(f"  Пропуск Фото {n} — уже есть в базе.")
                continue

            try:
                with open(filepath, "rb") as f:
                    file_obj = DjangoFile(f, name=filename)
                    filer_image = FilerImage.objects.create(
                        owner=user,
                        original_filename=filename,
                        file=file_obj,
                        folder=None,
                    )
                SliderItem.objects.create(
                    title=f"Фото {n}",
                    image=filer_image,
                    order=n,
                    is_active=True,
                )
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"  Добавлено: Фото {n}"))
            except Exception as e:
                self.stderr.write(self.style.ERROR(f"  Ошибка при добавлении {filename}: {e}"))

        if created_count:
            self.stdout.write(
                self.style.SUCCESS(f"Добавлено фотографий: {created_count}.")
            )
        else:
            self.stdout.write("Новых фотографий не добавлено.")
