



# ============================================================================
#  Imorts modules
# ============================================================================
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
# ============================================================================


# ============================================================================
# Mixin Class for delete bulk items 
# ============================================================================
class BulkDeleteMixin:

    @action(detail=False, methods=['delete'], url_path='bulk-delete')
    def bulk_delete(self, request):
        ids = request.data.get('ids', [])
        # check if not has ids return error message
        if not ids:
            return Response({"error": "Les identifiants sont requis"}, status=status.HTTP_400_BAD_REQUEST)
        
        # Get model class from self queryset
        model_class = self.queryset.model
        # Get Items by ids from model class
        items = model_class.objects.filter(id__in=ids)
        # Count items
        deleted_count = items.count()
        # Check if not has any deleted_count return error message
        if not deleted_count:
            return Response({"error": "Aucun élément trouvé"}, status=status.HTTP_404_NOT_FOUND)
        # delete items bulk
        items.delete()
        #  Retirn Response True status & successfully message
        return Response(
            {
                "status": True,
                "message": f"{deleted_count} élément(s) supprimé(s) avec succès"
            }, 
            status=status.HTTP_200_OK
        )
# ============================================================================


