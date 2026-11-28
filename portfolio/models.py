

# ==============================================================================
# Import Django and project modules
# ==============================================================================
from django.db import models
from django.conf import settings
from utils.BaseModel import BaseModel
from utils.helpers.models_mixins import FileDeleteMixin, upload_to 
from catalogs.models import Service
# ==============================================================================



# ==============================================================================
# Portfolio Model
# ==============================================================================
class Portfolio(BaseModel):

    # --------------------------------------------------------------------------
    # Content
    # - title       : name of the portfolio project
    # - description : short summary shown in the portfolio list
    # - details     : long description shown on the project detail page
    # - demo_link   : optional URL to a live demo or external preview
    # --------------------------------------------------------------------------
    title       = models.CharField(max_length=255, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    details     = models.TextField(blank=True, verbose_name="Détails")
    demo_link   = models.URLField(blank=True, verbose_name="Lien de démo")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Related Services
    # A portfolio project can involve several services (Web Dev, Mobile...).
    # ManyToMany because one project may use multiple services and
    # one service may appear in multiple portfolio projects.
    # --------------------------------------------------------------------------
    services = models.ManyToManyField(
        Service,
        related_name="portfolios",
        blank=True,
        verbose_name="Services",
        help_text="Services utilisés dans ce projet",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Staff Members
    # Employees and/or admins who worked on this portfolio project.
    # ManyToMany because a project can involve multiple staff members.
    # limit_choices_to restricts the choices to staff users only (not clients).
    # --------------------------------------------------------------------------
    users = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="portfolios",
        limit_choices_to={"is_staff": True},
        blank=True,
        verbose_name="Équipe",
        help_text="Membres de l'équipe ayant travaillé sur ce projet",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Visibility
    # Controls whether the portfolio project is shown on the public website.
    # --------------------------------------------------------------------------
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Configuration & Database Optimization
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Portfolio"
        verbose_name_plural = "Portfolios"
        # Displays portfolio projects from newest to oldest.
        ordering = ["-created_at"]
        # Optimizes queries filtering by activity status and creation date.
        indexes = [
            models.Index(fields=["is_active", "created_at"]),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title
    # --------------------------------------------------------------------------
# ==============================================================================



# ==============================================================================
# Portfolio Image Model
# ==============================================================================
class PortfolioImage(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Parent Portfolio
    # Each image belongs to one portfolio project.
    # CASCADE deletes all images when the portfolio project is deleted.
    # --------------------------------------------------------------------------
    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Portfolio",
        help_text="Le projet portfolio auquel cette image appartient",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Image
    # Screenshot or visual of the portfolio project.
    # --------------------------------------------------------------------------
    image = models.ImageField(upload_to=upload_to("portfolios"), verbose_name="Image")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Image de portfolio"
        verbose_name_plural = "Images de portfolio"
        # Displays images by creation date.
        ordering = ["created_at"]
        # Optimizes queries filtering by portfolio
        indexes = [
            models.Index(fields=["portfolio"]),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.portfolio.title
    # --------------------------------------------------------------------------
# ==============================================================================