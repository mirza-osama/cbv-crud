from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from accounts.mixins import StaffRequiredMixin

from .models import Student
from .forms import StudentForm

# Create your views here.

class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("student_list")
    success_message = "student added successfully"
    
    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["title"] = "Add Student"

        context["button"] = "Save"

        return context

class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 5
    
    def get_queryset(self):
        search = self.request.GET.get("search")
        queryset = Student.objects.all()
        
        if search:
            queryset = queryset .filter(
                Q(name__icontains = search) |
                Q(email__icontains=search) |
                Q(phone__icontains=search)
            )
            
        return queryset
    
class StudentDetailView(DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"
    pk_url_kwarg = "pk"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["title"] = "Student Details"

        return context
    
class StudentUpdateView(

    SuccessMessageMixin,

    UpdateView

):

    model = Student

    form_class = StudentForm

    template_name = "students/student_form.html"

    success_url = reverse_lazy("student_list")

    success_message = "Student Updated Successfully."

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["title"] = "Update Student"

        context["button"] = "Update"

        return context
    

class StudentDeleteView(
    StaffRequiredMixin,
    SuccessMessageMixin,
    DeleteView
):
    
    model = Student

    template_name = "students/student_confirm_delete.html"

    success_url = reverse_lazy("dashboard")

    success_message = "Student deleted successfully."
    
    
        
       

    