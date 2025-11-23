from django_filters import rest_framework as filters
from .models import Post

class PostFilter(filters.FilterSet):
    created_at__year = filters.NumberFilter(field_name='created_at', lookup_expr='year')
    created_at__month = filters.NumberFilter(field_name='created_at', lookup_expr='month')
    created_at__day = filters.NumberFilter(field_name='created_at', lookup_expr='day')
    created_at__gt = filters.DateTimeFilter(field_name='created_at', lookup_expr='gt')
    created_at__lt = filters.DateTimeFilter(field_name='created_at', lookup_expr='lt')
    created_at__date = filters.DateFilter(field_name='created_at', lookup_expr='date')

    class Meta:
        model = Post
        fields = [
            'owner__username',
            'created_at__year',
            'created_at__month',
            'created_at__day',
            'created_at__date',
            'created_at__gt',
            'created_at__lt',
        ]
