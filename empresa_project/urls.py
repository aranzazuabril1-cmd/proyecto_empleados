from django.contrib import admin
from django.urls import path
from empleados.views import EmpleadoListView, EmpleadoCreateView, EmpleadoUpdateView, EmpleadoDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', EmpleadoListView.as_view(), name='empleado_list'),
    path('nuevo/', EmpleadoCreateView.as_view(), name='empleado_create'),
    path('editar/<int:pk>/', EmpleadoUpdateView.as_view(), name='empleado_update'),
    path('eliminar/<int:pk>/', EmpleadoDeleteView.as_view(), name='empleado_delete'),
]