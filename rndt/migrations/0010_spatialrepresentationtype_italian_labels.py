from django.db import migrations

# identifier -> (English label set by geonode's own 0103 migration, official Italian label)
LABELS = {
    "vector": ("Vector", "Dati vettoriali"),
    "grid": ("Grid", "Dati raster"),
    "textTable": ("Text table", "Tabella di dati alfanumerici"),
    "tin": ("TIN / Triangulated irregular network", "TIN"),
    "stereoModel": ("Stereo model", "Modello stereoscopico"),
    "video": ("Video", "Video"),
}


def set_italian_labels(apps, schema_editor):
    """
    Replaces gn_description with the official RNDT Italian label, but only for rows
    still holding the English label that geonode's own migration just set, so any
    value a user already hand-populated in Italian (or otherwise customized) is left alone.
    """
    SpatialRepresentationType = apps.get_model("base", "SpatialRepresentationType")
    for identifier, (english, italian) in LABELS.items():
        SpatialRepresentationType.objects.filter(identifier=identifier, gn_description=english).update(
            gn_description=italian
        )


def restore_english_labels(apps, schema_editor):
    SpatialRepresentationType = apps.get_model("base", "SpatialRepresentationType")
    for identifier, (english, italian) in LABELS.items():
        SpatialRepresentationType.objects.filter(identifier=identifier, gn_description=italian).update(
            gn_description=english
        )


class Migration(migrations.Migration):

    dependencies = [
        ("rndt", "0009_fix_migrated_metadata"),
        ("base", "0103_spatialrepresentationtype_gn_description_labels"),
    ]

    operations = [
        migrations.RunPython(set_italian_labels, restore_english_labels),
    ]
