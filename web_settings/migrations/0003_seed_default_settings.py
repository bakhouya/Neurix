
from django.db import migrations


# ==============================================================================
# Create Default Platform Settings & Policy
# ==============================================================================
def create_default_data(apps, schema_editor):

    # --------------------------------------------------------------------------
    # Models
    # --------------------------------------------------------------------------
    PlatformSettings = apps.get_model("web_settings", "PlatformSettings")
    Policy = apps.get_model("web_settings", "Policy")

    db_alias = schema_editor.connection.alias
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Platform Settings
    # --------------------------------------------------------------------------
    PlatformSettings.objects.using(db_alias).get_or_create(
        singleton_key=1,
        defaults={
            "logo": None,
            "favicon": None,

            "title": "Agoura",
            "description": (
                "Agoura is a software development company dedicated to designing, "
                "developing, and delivering innovative digital solutions that help "
                "businesses grow and succeed. We combine creativity, modern technologies, "
                "and strategic thinking to transform ideas into reliable, scalable, "
                "and high-performance digital products. From custom websites and web "
                "applications to advanced business platforms and tailored software "
                "solutions, our goal is to simplify processes, improve efficiency, "
                "and create meaningful digital experiences. We work closely with our "
                "clients throughout every stage of the development process, ensuring "
                "that each solution meets their needs, supports their objectives, "
                "and creates long-term value."
            ),

            "email": "",
            "phone": "",
            "address": "",

            "facebook": "",
            "instagram": "",
            "linkedin": "",
            "twitter": "",
            "youtube": "",
        },
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Policy
    # --------------------------------------------------------------------------
    Policy.objects.using(db_alias).get_or_create(
        singleton_key=1,
        defaults={
            "title": "Privacy Policy & Terms of Use",
            "description": """
                Welcome to Agoura. By accessing and using our website, you agree to
                respect the terms and conditions described in this policy.

                1. Website Usage

                This website is intended to provide information about Agoura, its services,
                projects, and digital solutions. Users agree to use the website responsibly
                and not engage in any activity that could damage, disrupt, or compromise
                its functionality, security, or availability.

                2. Information Collection

                When you contact us, submit a booking request, or use our website forms,
                we may collect information such as your name, email address, phone number,
                and details related to your project or inquiry. This information is used
                only to respond to your requests and provide the services you require.

                3. Data Protection

                We take reasonable technical and organizational measures to protect the
                personal information submitted through our website against unauthorized
                access, alteration, disclosure, or destruction.

                4. Communication

                We may use the contact information you provide to communicate with you
                about your inquiries, bookings, meetings, and ongoing projects. We do not
                use your information for unrelated purposes without an appropriate basis.

                5. Intellectual Property

                Unless otherwise stated, the website design, branding, written content,
                graphics, and other materials published by Agoura are protected by
                applicable intellectual property laws. They may not be copied, reproduced,
                or redistributed without prior authorization.

                6. Third-Party Services

                Our website may contain links to external websites or services. Agoura
                is not responsible for the content, privacy practices, or policies of
                third-party platforms.

                7. Policy Updates

                Agoura reserves the right to update this policy when necessary. Any
                modifications will be published on this page. Users are encouraged to
                review this policy periodically.

                8. Contact

                For questions or requests concerning this policy, you may contact us
                through the contact information provided on our website.

                By continuing to use this website, you acknowledge that you have read
                and understood this policy.
                """,
        },
    )
    # --------------------------------------------------------------------------


# ==============================================================================
# Migration
# ==============================================================================
class Migration(migrations.Migration):

    dependencies = [
        ("web_settings", "0001_initial"),
        ("web_settings", "0002_policy"),
    ]

    operations = [
        migrations.RunPython(
            create_default_data,
            migrations.RunPython.noop,
        ),
    ]
# ==============================================================================
