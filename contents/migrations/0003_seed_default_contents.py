
# ==============================================================================
# Import Django Migration Tools
# ==============================================================================
from django.db import migrations
# ==============================================================================


# ==============================================================================
# Create Default Data
# ==============================================================================
def create_default_data(apps, schema_editor):

    # --------------------------------------------------------------------------
    # Database Alias
    # --------------------------------------------------------------------------
    db_alias = schema_editor.connection.alias
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Historical Models
    # --------------------------------------------------------------------------
    SectionSetting = apps.get_model("contents", "SectionSetting")
    Pricing = apps.get_model("contents", "Pricing")
    ProposedMode = apps.get_model("contents", "ProposedMode")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Default Sections
    # --------------------------------------------------------------------------
    sections = [
        {
            "key": "hero",
            "title": "Transformez vos idées en solutions digitales",
            "subtitle": "Innovation et expertise",
            "description": "Nous accompagnons votre entreprise dans la création de solutions numériques modernes, performantes et adaptées à vos besoins.",
            "order": 1,
        },
        {
            "key": "about",
            "title": "À propos de nous",
            "subtitle": "Votre partenaire digital",
            "description": "Nous sommes une équipe passionnée par la technologie et l'innovation, dédiée à la réalisation de projets numériques de qualité.",
            "order": 2,
        },
        {
            "key": "projects",
            "title": "Nos réalisations",
            "subtitle": "Des projets qui font la différence",
            "description": "Découvrez une sélection de nos projets réalisés pour répondre aux besoins de nos clients.",
            "order": 3,
        },
        {
            "key": "services",
            "title": "Nos services",
            "subtitle": "Des solutions adaptées à vos besoins",
            "description": "Nous proposons des services numériques complets pour accompagner votre entreprise dans son développement.",
            "order": 4,
        },
        {
            "key": "sectors",
            "title": "Nos secteurs d'activité",
            "subtitle": "Une expertise dans plusieurs domaines",
            "description": "Nous développons des solutions adaptées aux différents secteurs d'activité et à leurs exigences.",
            "order": 5,
        },
        {
            "key": "etaps",
            "title": "Notre processus",
            "subtitle": "Une méthode claire et structurée",
            "description": "Chaque projet suit un processus organisé afin de garantir une réalisation efficace et de qualité.",
            "order": 6,
        },
        {
            "key": "quality",
            "title": "Nos engagements",
            "subtitle": "La qualité au cœur de nos priorités",
            "description": "Nous nous engageons à fournir des solutions fiables, performantes et conçues pour durer.",
            "order": 7,
        },
        {
            "key": "contact",
            "title": "Contactez-nous",
            "subtitle": "Parlons de votre prochain projet",
            "description": "Vous avez une idée ou un projet ? Contactez notre équipe pour discuter de vos besoins.",
            "order": 8,
        },
        {
            "key": "faqs",
            "title": "Questions fréquentes",
            "subtitle": "Tout ce que vous devez savoir",
            "description": "Retrouvez les réponses aux questions les plus fréquentes concernant nos services et notre accompagnement.",
            "order": 9,
        },
        {
            "key": "testimonials",
            "title": "Avis de nos clients",
            "subtitle": "Ils nous font confiance",
            "description": "Découvrez les retours d'expérience de nos clients et leur satisfaction concernant nos réalisations.",
            "order": 10,
        },
    ]

    for section in sections:
        SectionSetting.objects.using(db_alias).get_or_create(
            key=section["key"],
            defaults={
                "title": section["title"],
                "subtitle": section["subtitle"],
                "description": section["description"],
                "is_active": True,
                "order": section["order"],
            },
        )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Default Pricing
    # --------------------------------------------------------------------------
    pricing_data = [
        {
            "label": "Tarif horaire",
            "price": "250.00",
            "currency": "MAD",
        },
        {
            "label": "Forfait journalier",
            "price": "1500.00",
            "currency": "MAD",
        },
        {
            "label": "Forfait hebdomadaire",
            "price": "7000.00",
            "currency": "MAD",
        },
        {
            "label": "Forfait mensuel",
            "price": "25000.00",
            "currency": "MAD",
        },
    ]

    for pricing in pricing_data:
        Pricing.objects.using(db_alias).get_or_create(
            label=pricing["label"],
            defaults={
                "price": pricing["price"],
                "currency": pricing["currency"],
                "is_active": True,
            },
        )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Default Proposed Modes
    # --------------------------------------------------------------------------
    modes = [
        {
            "name": "Présentiel",
            "is_online": False,
        },
        {
            "name": "Zoom",
            "is_online": True,
        },
        {
            "name": "Google Meet",
            "is_online": True,
        },
        {
            "name": "Téléphone",
            "is_online": True,
        },
    ]

    for mode in modes:
        ProposedMode.objects.using(db_alias).get_or_create(
            name=mode["name"],
            defaults={
                "is_online": mode["is_online"],
                "is_active": True,
            },
        )
    # --------------------------------------------------------------------------


# ==============================================================================
# Migration
# ==============================================================================
class Migration(migrations.Migration):

    dependencies = [
        ("contents", "0001_initial"),
        ("contents", "0002_proposedmode"),
    ]

    operations = [
        migrations.RunPython(
            create_default_data,
            reverse_code=migrations.RunPython.noop,
        ),
    ]
# ==============================================================================

