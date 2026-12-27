"""« Dreamland » devient « Dream Plan Do ».

Les lettres lumineuses du projet disent « Dream Plan Do » : le nom est corrigé
partout où il apparaît dans les contenus (projets, légendes, textes et images
du site), et l'identifiant URL ``dreamland`` devient ``dream-plan-do``.
L'ancienne adresse est redirigée par ``ProjectDetailView``.
"""
from django.db import migrations

OLD, NEW = "Dreamland", "Dream Plan Do"
OLD_SLUG, NEW_SLUG = "dreamland", "dream-plan-do"

TEXT_FIELDS = {
    "Project": (
        "title_fr", "title_de", "subtitle_fr", "subtitle_de", "summary_fr", "summary_de",
        "story_fr", "story_de", "event_type_fr", "event_type_de", "keywords_fr", "keywords_de",
    ),
    "ProjectImage": ("caption_fr", "caption_de"),
    "SiteImage": ("alt_fr", "alt_de"),
    "SiteText": ("text_fr", "text_de"),
}


def forwards(apps, schema_editor):
    for model_name, fields in TEXT_FIELDS.items():
        model = apps.get_model("core", model_name)
        for field in fields:
            for row in model.objects.filter(**{"%s__contains" % field: OLD}):
                value = getattr(row, field).replace(OLD, NEW)
                model.objects.filter(pk=row.pk).update(**{field: value})

    Project = apps.get_model("core", "Project")
    if not Project.objects.filter(slug=NEW_SLUG).exists():
        Project.objects.filter(slug=OLD_SLUG).update(slug=NEW_SLUG)


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0006_candy_bar"),
    ]

    operations = [
        migrations.RunPython(forwards, migrations.RunPython.noop),
    ]
