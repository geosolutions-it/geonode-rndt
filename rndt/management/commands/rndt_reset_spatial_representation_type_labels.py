from django.core.management.base import BaseCommand
from geonode.base.management.command_utils import setup_logger
from geonode.base.models import SpatialRepresentationType


logger = setup_logger()

# identifier -> official Italian label (RNDT spec)
ITALIAN_LABELS = {
    "vector": "Dati vettoriali",
    "grid": "Dati raster",
    "textTable": "Tabella di dati alfanumerici",
    "tin": "TIN",
    "stereoModel": "Modello stereoscopico",
    "video": "Video",
}


class Command(BaseCommand):
    help = (
        "Force-reset SpatialRepresentationType.gn_description to the official RNDT Italian labels, "
        "unconditionally, regardless of any current customization"
    )

    def add_arguments(self, parser):
        parser.add_argument("action", choices=("check", "fix"))

    def handle(self, *args, action, **options):
        changed = 0
        for identifier, label in ITALIAN_LABELS.items():
            try:
                obj = SpatialRepresentationType.objects.get(identifier=identifier)
            except SpatialRepresentationType.DoesNotExist:
                logger.warning(f"SpatialRepresentationType '{identifier}' not found")
                continue
            if obj.gn_description != label:
                logger.info(f"{identifier}: '{obj.gn_description}' -> '{label}'")
                changed += 1
                if action == "fix":
                    obj.gn_description = label
                    obj.save(update_fields=["gn_description"])

        if action == "fix":
            logger.info(f"{changed} spatial representation type labels reset")
        else:
            logger.info(f"{changed} spatial representation type labels would be reset")
