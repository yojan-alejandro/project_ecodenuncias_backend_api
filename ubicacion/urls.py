from django.urls import path
from .views import (
    TerritorialListCreateView, TerritorialDetailView,
    MunicipioListCreateView, MunicipioDetailView,
    OficinaListCreateView, OficinaDetailView,
    DependenciaListCreateView, DependenciaDetailView
)

urlpatterns = [
    path('territoriales/', TerritorialListCreateView.as_view(), name='territorial-list'),
    path('territoriales/<int:pk>/', TerritorialDetailView.as_view(), name='territorial-detail'),
    path('municipios/', MunicipioListCreateView.as_view(), name='municipio-list'),
    path('municipios/<int:pk>/', MunicipioDetailView.as_view(), name='municipio-detail'),
    path('oficinas/', OficinaListCreateView.as_view(), name='oficina-list'),
    path('oficinas/<int:pk>/', OficinaDetailView.as_view(), name='oficina-detail'),
    path('dependencias/', DependenciaListCreateView.as_view(), name='dependencia-list'),
    path('dependencias/<int:pk>/', DependenciaDetailView.as_view(), name='dependencia-detail'),
]