"""Remplace la photo des lettres lumineuses « Dream Plan Do ».

``seed_content`` ignore un projet déjà chargé : la nouvelle photo livrée dans
``core/assets`` est donc recopiée ici dans ``MEDIA_ROOT``. Rien n'est touché
si l'image a été remplacée entre-temps dans l'administration.
"""
from pathlib import Path

from django.core.files import File
from django.core.files.storage import default_storage
from django.db import migrations

ASSET = Path(__file__).resolve().parents[1] / "assets" / "dreamland-letters.jpg"
STORED_NAME = "projects/gallery/dreamland-letters.jpg"


def forwards(apps, schema_editor):
    ProjectImage = apps.get_model("core", "ProjectImage")
    if not ASSET.is_file() or not ProjectImage.objects.filter(image=STORED_NAME).exists():
        return
    if default_storage.exists(STORED_NAME):
        default_storage.delete(STORED_NAME)
    with open(ASSET, "rb") as handle:
        default_storage.save(STORED_NAME, File(handle))


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0007_dream_plan_do"),
    ]

    operations = [
        migrations.RunPython(forwards, migrations.RunPython.noop),
    ]
