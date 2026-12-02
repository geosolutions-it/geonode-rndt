from django.db import migrations
from django.db.models import Q

# identifier -> (original fixture label, English label from geonode's 0103, official Italian label)
LABELS = {
    "vector": (
        "vector data is used to represent geographic data",
        "Vector",
        "Dati vettoriali",
    ),
    "grid": (
        "grid data is used to represent geographic data",
        "Grid",
        "Dati raster",
    ),
    "textTable": (
        "textual or tabular data is used to represent geographic data",
        "Text table",
        "Tabella di dati alfanumerici",
    ),
    "tin": (
        "triangulated irregular network",
        "TIN / Triangulated irregular network",
        "TIN",
    ),
    "stereoModel": (
        "three-dimensional view formed by the intersecting homologous rays of an overlapping pair of images",
        "Stereo model",
        "Modello stereoscopico",
    ),
    "video": (
        "scene from a video recording",
        "Video",
        "Video",
    ),
}


def set_italian_labels(apps, schema_editor):
    # Matches fixture-default or 0103-English text only, so a user customization is left alone.
    # Covers fixture->Italian directly (0103 not installed yet / not run yet) and English->Italian
    # (0103 already ran) - correct on 5.1.1, 5.1.1->5.1.x->master and 5.1.1->master alike,
    # regardless of install order between this migration and 0103. See #126.
    SpatialRepresentationType = apps.get_model("base", "SpatialRepresentationType")
    for identifier, (original, english, italian) in LABELS.items():
        SpatialRepresentationType.objects.filter(identifier=identifier).filter(
            Q(gn_description=original) | Q(gn_description=english)
        ).update(gn_description=italian)


def restore_english_labels(apps, schema_editor):
    SpatialRepresentationType = apps.get_model("base", "SpatialRepresentationType")
    for identifier, (_original, english, italian) in LABELS.items():
        SpatialRepresentationType.objects.filter(identifier=identifier, gn_description=italian).update(
            gn_description=english
        )


class Migration(migrations.Migration):

    dependencies = [
        ("rndt", "0009_fix_migrated_metadata"),
        # Not 0103 (doesn't exist on 5.1.1 -> missing-node error). 0100 is 5.1.1's latest base
        # migration, so it's satisfiable on 5.1.1, 5.1.x and master alike. See set_italian_labels().
        ("base", "0100_migrate_extrametadata_to_sparsefields"),
    ]

    operations = [
        migrations.RunPython(set_italian_labels, restore_english_labels),
    ]
