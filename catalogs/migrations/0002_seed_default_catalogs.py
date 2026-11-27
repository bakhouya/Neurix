

from django.db import migrations
from contents.models import SectionSetting

# ==============================================================================
# Création des données par défaut du catalogue
# ==============================================================================
def create_default_catalog_data(apps, schema_editor):

    # --------------------------------------------------------------------------
    # Modèles
    # --------------------------------------------------------------------------
    SectionSetting = apps.get_model("contents", "SectionSetting")

    Service = apps.get_model("catalogs", "Service")
    Sector = apps.get_model("catalogs", "Sector")
    Quality = apps.get_model("catalogs", "Quality")
    Etape = apps.get_model("catalogs", "Etape")
    FAQ = apps.get_model("catalogs", "FAQ")
    About = apps.get_model("catalogs", "About")
    Hero = apps.get_model("catalogs", "Hero")

    db_alias = schema_editor.connection.alias
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Récupération des sections parentes
    # --------------------------------------------------------------------------
    def get_section(key):
        return SectionSetting.objects.using(db_alias).get(key=key)

    services_section = get_section("services")
    sectors_section = get_section("sectors")
    quality_section = get_section("quality")
    etaps_section = get_section("etaps")
    faqs_section = get_section("faqs")
    about_section = get_section("about")
    hero_section = get_section("hero")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Services (4 éléments par défaut)
    # --------------------------------------------------------------------------
    services_data = [
        {
            "title": "Développement Web",
            "description": (
                "Nous concevons et développons des sites web modernes, "
                "responsives et performants, adaptés aux besoins de votre entreprise. "
                "Nos solutions mettent l'accent sur l'expérience utilisateur, "
                "la fonctionnalité, la sécurité et l'évolutivité à long terme."
            ),
        },
        {
            "title": "Développement de Logiciels sur Mesure",
            "description": (
                "Nous créons des logiciels personnalisés conçus pour répondre "
                "aux besoins spécifiques de votre activité. Nos solutions permettent "
                "de simplifier les opérations, d'automatiser les tâches répétitives "
                "et d'améliorer la productivité de votre entreprise."
            ),
        },
        {
            "title": "Développement E-commerce",
            "description": (
                "Nous réalisons des boutiques en ligne complètes et intuitives, "
                "avec une gestion efficace des produits, des commandes, des stocks "
                "et des paiements. Chaque plateforme est pensée pour offrir une "
                "expérience d'achat fluide et agréable à vos clients."
            ),
        },
        {
            "title": "Conception UI/UX",
            "description": (
                "Nous concevons des interfaces modernes, élégantes et faciles "
                "à utiliser. Notre approche associe esthétique, ergonomie et "
                "simplicité afin de créer des expériences numériques cohérentes "
                "et adaptées aux attentes de vos utilisateurs."
            ),
        },
    ]
    for item in services_data:
        Service.objects.using(db_alias).get_or_create(
            section_id = services_section.pk,
            title = item["title"],
            defaults={
                "description": item["description"],
                "image": None,
                "is_active": True,
            },
        )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Secteurs d'activité (4 éléments par défaut)
    # --------------------------------------------------------------------------
    sectors_data = [
        {
            "title": "Santé",
            "description": (
                "Nous accompagnons les professionnels et les établissements "
                "de santé dans leur transformation numérique grâce à des solutions "
                "qui facilitent la gestion des services, l'organisation des données "
                "et l'amélioration de l'efficacité opérationnelle."
            ),
        },
        {
            "title": "Commerce et Distribution",
            "description": (
                "Nous développons des plateformes digitales pour les commerces "
                "et les entreprises de distribution, permettant de gérer les produits, "
                "les ventes, les stocks et les commandes tout en améliorant "
                "l'expérience des clients."
            ),
        },
        {
            "title": "Éducation et Formation",
            "description": (
                "Nous créons des plateformes numériques destinées aux établissements "
                "éducatifs et aux organismes de formation. Nos solutions facilitent "
                "l'apprentissage en ligne, la gestion des étudiants et le partage "
                "des connaissances."
            ),
        },
        {
            "title": "Entreprises et Finance",
            "description": (
                "Nous proposons des solutions logicielles qui aident les entreprises "
                "à organiser leurs activités, gérer leurs informations, suivre leurs "
                "opérations et prendre des décisions plus efficaces."
            ),
        },
    ]
    for item in sectors_data:
        Sector.objects.using(db_alias).get_or_create(
            section_id=sectors_section.pk,
            title=item["title"],
            defaults={
                "description": item["description"],
                "image": None,
                "is_active": True,
            },
        )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Qualité et engagements (4 éléments par défaut)
    # --------------------------------------------------------------------------
    quality_data = [
        {
            "title": "Qualité avant tout",
            "description": (
                "Nous accordons une importance particulière à la qualité de chaque "
                "solution développée. Notre travail repose sur une structure solide, "
                "des tests rigoureux et une attention constante aux détails afin "
                "de garantir des produits fiables et performants."
            ),
        },
        {
            "title": "Technologies modernes",
            "description": (
                "Nous utilisons des technologies modernes et adaptées aux besoins "
                "de chaque projet. Notre objectif est de développer des solutions "
                "sécurisées, évolutives et faciles à maintenir, capables "
                "d'accompagner la croissance de votre activité."
            ),
        },
        {
            "title": "Satisfaction client",
            "description": (
                "Nous plaçons les besoins et les objectifs de nos clients au cœur "
                "de notre démarche. Une communication régulière et une collaboration "
                "transparente nous permettent de proposer des solutions qui "
                "correspondent réellement à leurs attentes."
            ),
        },
        {
            "title": "Amélioration continue",
            "description": (
                "Nous cherchons constamment à améliorer nos méthodes de travail, "
                "nos compétences et la qualité de nos réalisations. Nous faisons "
                "évoluer nos solutions afin de répondre aux nouvelles exigences "
                "technologiques et aux besoins de nos clients."
            ),
        },
    ]
    for item in quality_data:
        Quality.objects.using(db_alias).get_or_create(
            section_id=quality_section.pk,
            title=item["title"],
            defaults={
                "description": item["description"],
                "image": None,
                "is_active": True,
            },
        )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Étapes du processus de travail (4 éléments par défaut)
    # --------------------------------------------------------------------------
    etapes_data = [
        {
            "title": "Découverte et Analyse",
            "description": (
                "Nous commençons par échanger avec vous afin de comprendre votre "
                "idée, vos objectifs commerciaux et vos besoins. Cette première "
                "étape nous permet de définir clairement les fonctionnalités "
                "attendues et le périmètre du projet."
            ),
            "order": 1,
        },
        {
            "title": "Planification et Conception",
            "description": (
                "Nous élaborons une stratégie adaptée à votre projet, définissons "
                "son architecture technique et préparons la conception de "
                "l'interface utilisateur. Chaque décision est prise en fonction "
                "de vos objectifs et de l'expérience souhaitée."
            ),
            "order": 2,
        },
        {
            "title": "Développement et Tests",
            "description": (
                "Notre équipe passe à la réalisation de votre solution en intégrant "
                "les fonctionnalités prévues. Nous effectuons ensuite des tests "
                "approfondis pour vérifier le bon fonctionnement, la sécurité "
                "et les performances de l'application."
            ),
            "order": 3,
        },
        {
            "title": "Lancement et Accompagnement",
            "description": (
                "Après validation, nous procédons au déploiement de votre solution "
                "et vérifions son bon fonctionnement en environnement réel. "
                "Nous restons disponibles pour vous accompagner, assurer le suivi "
                "et apporter les améliorations nécessaires."
            ),
            "order": 4,
        },
    ]
    for item in etapes_data:
        Etape.objects.using(db_alias).get_or_create(
            section_id=etaps_section.pk,
            title=item["title"],
            defaults={
                "description": item["description"],
                "order": item["order"],
                "is_active": True,
            },
        )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Questions fréquentes (4 éléments par défaut)
    # --------------------------------------------------------------------------
    faqs_data = [
        {
            "question": "Quels sont les services proposés par Agoura ?",
            "answer": (
                "Agoura propose plusieurs services dans le domaine du développement "
                "numérique, notamment la création de sites web, le développement "
                "de logiciels sur mesure, la réalisation de plateformes e-commerce "
                "et la conception d'interfaces UI/UX. Chaque solution est adaptée "
                "aux besoins et aux objectifs de votre entreprise."
            ),
        },
        {
            "question": "Comment se déroule le démarrage d'un projet ?",
            "answer": (
                "Chaque projet commence par un échange afin de comprendre votre idée, "
                "vos besoins et les résultats souhaités. Nous analysons ensuite "
                "les exigences, définissons les fonctionnalités nécessaires et "
                "préparons une proposition adaptée accompagnée d'un plan de réalisation."
            ),
        },
        {
            "question": "Combien de temps faut-il pour réaliser un projet ?",
            "answer": (
                "La durée de réalisation dépend de plusieurs facteurs, notamment "
                "la complexité du projet, le nombre de fonctionnalités et les "
                "technologies nécessaires. Après avoir étudié vos besoins, "
                "nous vous communiquons une estimation du délai de réalisation."
            ),
        },
        {
            "question": "Est-il possible de demander des modifications pendant le développement ?",
            "answer": (
                "Oui, nous maintenons une communication régulière avec nos clients "
                "tout au long du développement. Toute demande de modification est "
                "étudiée afin d'évaluer son impact sur les fonctionnalités prévues, "
                "le planning et le périmètre initial du projet."
            ),
        },
    ]
    for index, item in enumerate(faqs_data, start=1):
        FAQ.objects.using(db_alias).get_or_create(
            section_id=faqs_section.pk,
            question=item["question"],
            defaults={
                "answer": item["answer"],
                "order": index,
                "is_active": True,
            },
        )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # À propos (1 seul élément - Singleton)
    # --------------------------------------------------------------------------
    About.objects.using(db_alias).get_or_create(
        singleton_key=1,
        defaults={
            "section_id": about_section.pk,
            "image": None,
            "feature_1": "Des solutions créatives et innovantes",
            "feature_2": "Des technologies modernes et évolutives",
            "feature_3": "Une approche centrée sur le client",
        },
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Hero (1 seul élément - Singleton)
    # --------------------------------------------------------------------------
    Hero.objects.using(db_alias).get_or_create(
        singleton_key=1,
        defaults={
            "section_id": hero_section.pk,
            "video": None,
            "title": "Nous créons des solutions numériques qui ",
            "subtitle": "font avancer votre entreprise",
            "description": (
                "Agoura accompagne les entreprises dans leur transformation "
                "numérique en concevant des solutions logicielles modernes, "
                "performantes et adaptées à leurs ambitions. De la première idée "
                "jusqu'à la mise en ligne, nous donnons vie à vos projets grâce "
                "à la créativité, à l'innovation et à notre expertise technique."
            ),
            "status_btn_1": True,
            "link_btn_1": "#Contact",
            "text_btn_1": "Démarrer votre projet",
            "status_btn_2": True,
            "link_btn_2": "#Projects",
            "text_btn_2": "Découvrir nos réalisations",
        },
    )
    # --------------------------------------------------------------------------


# ==============================================================================
# Migration
# ==============================================================================
class Migration(migrations.Migration):

    dependencies = [
        # Dépendance : création des modèles de l'application catalogs.
        ("catalogs", "0001_initial"),

        # Dépendance : création de SectionSetting et des sections par défaut.
        # Remplacer par la dernière migration de contents qui crée ces données.
        ("contents", "0003_seed_default_contents"),
        ("contents", "0001_initial"),
        ("contents", "0002_proposedmode"),
    ]

    operations = [
        migrations.RunPython(
            create_default_catalog_data,
            migrations.RunPython.noop,
        ),
    ]
# ==============================================================================

