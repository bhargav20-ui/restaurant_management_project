from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Item
from .serializers import ItemSerializer


class ItemView(ListCreateAPIView):
    serializer_class = ItemSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)

    def get_queryset(self):
        items = Item.objects.order_by("item_name", "pk")
        term = self.request.query_params.get("q", "").strip()[:150]
        return items.filter(item_name__icontains=term) if term else items
