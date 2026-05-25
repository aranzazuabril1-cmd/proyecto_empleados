from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Empleado

# Fase 1: Listar empleados
class EmpleadoListView(ListView):
    model = Empleado
    template_name = 'empleados/empleado_list.html'

# Fase 2: Agregar empleado
class EmpleadoCreateView(CreateView):
    model = Empleado
    fields = ['nombre', 'puesto', 'salario']
    template_name = 'empleados/empleado_form.html'
    success_url = reverse_lazy('empleado_list')

# Fase 3: Modificar datos de empleado existente
class EmpleadoUpdateView(UpdateView):
    model = Empleado
    fields = ['nombre', 'puesto', 'salario']
    template_name = 'empleados/empleado_form.html'
    success_url = reverse_lazy('empleado_list')

# Fase 4: Eliminar empleados
class EmpleadoDeleteView(DeleteView):
    model = Empleado
    template_name = 'empleados/empleado_confirm_delete.html'
    success_url = reverse_lazy('empleado_list')