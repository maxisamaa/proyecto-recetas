from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contacto/', views.contacto, name='contacto'),
    path('recetario/<int:indice>/',views.producto_funcion, name='detalle'),
    path('recetario/', views.recetario, name='recetario'),
    path('contacto-exito/', views.contacto_exito, name='contacto_exito'),
    path('error-receta/', views.error_receta, name='error_receta'),
    path('registrar-evento/', views.registrar_evento, name='registrar_evento'),
    path('eventos/', views.ListadeEventos, name='eventitos'),
    path('registro-exito/', views.registro_exito, name='registroexitoso'),
]     