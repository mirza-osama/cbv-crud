from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.contrib.auth.models import User
from django.views.generic import FormView, ListView, UpdateView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from students.models import Student
from .forms import TeacherSignupForm, TeacherLoginForm, TeacherProfileForm, TeacherUserForm
from .models import TeacherProfile
from django.views import View
from django.shortcuts import render,redirect
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.views import PasswordChangeDoneView
from accounts.mixins import StaffRequiredMixin
from django.contrib.auth.views import (

PasswordResetView,

PasswordResetDoneView,

PasswordResetConfirmView,

PasswordResetCompleteView

)


# Create your views here.

class TeacherSignup(FormView):
    template_name = "accounts/signup.html"
    form_class = TeacherSignupForm
    success_url = reverse_lazy("teacher_login")
    
    def form_valid(self, form):
        user = form.save(commit= False)
        
        user.is_staff = True
        user.save()
        
        messages.success(
            self.request,
            "Teacher signup successdully"
        )

        return super(FormView, self).form_valid(form)
    
    def form_invalid(self, form):
        messages.error(
            self.request,
            "Please Correct the error below"
        )
        return super().form_invalid(form)
    
class TeacherLoginView(
    SuccessMessageMixin,
    LoginView
):
    template_name = "accounts/login.html"
    authentication_form = TeacherLoginForm
    redirect_authenticated_user = True
    
    def form_valid(self,form):

        messages.success(
            self.request,
            "Welcome {}".format(
                self.request.user.username
            )
        )

        return super().form_valid(form) 
    
class Dashboardview(LoginRequiredMixin, ListView):
    model = Student
    template_name = "accounts/dashboard.html"
    context_object_name="students"

    paginate_by=10
    
    def dispatch(self, request, *args, **kwargs):
        if not User.is_staff:
            messages.error(
                request,
                "Access Denied"
            )
            return redirect("teacher_login")

        return super().dispatch(request, *args, **kwargs)
    
    def get_context_data(self,**kwargs):

        context=super().get_context_data(**kwargs)

        context["total_students"]=Student.objects.count()

        return context
    
class TeacherLogoutView(LogoutView):

    next_page="teacher_login"
    http_method_names = ['get', 'post', 'options']  # GET allow karne ke liye

class TeacherProfileUpdateView(

    LoginRequiredMixin,

    View

):
    template_name="accounts/profile.html"
    
    def get(self,request):

        user_form=TeacherUserForm(

            instance=request.user

        )

        profile_form=TeacherProfileForm(

            instance=request.user.profile

        )

        context={

            "user_form":user_form,

            "profile_form":profile_form

        }

        return render(

            request,

            self.template_name,

            context

        )

    def post(self,request):

        user_form=TeacherUserForm(

            request.POST,

            instance=request.user

        )

        profile_form=TeacherProfileForm(

            request.POST,

            request.FILES,

            instance=request.user.profile

        )

        if user_form.is_valid() and profile_form.is_valid():

            user_form.save()

            profile_form.save()

            messages.success(

                request,

                "Profile Updated Successfully."

            )

            return redirect(

                "teacher_profile"

            )

        return render(

            request,

            self.template_name,

            {

                "user_form":user_form,

                "profile_form":profile_form

            }

        )

class TeacherPasswordChangeView(

    LoginRequiredMixin,

    PasswordChangeView

):

    template_name="accounts/password_change.html"

    success_url=reverse_lazy(

        "password_change_done"

    )

class TeacherPasswordDoneView(

    LoginRequiredMixin,

    PasswordChangeDoneView

):

    template_name="accounts/password_change_done.html"
        

class TeacherPasswordResetView(

PasswordResetView

):

    template_name="accounts/password_reset.html"

    email_template_name="accounts/password_reset_email.html"

    success_url=reverse_lazy(

        "password_reset_done"

    )

class TeacherPasswordResetDoneView(

PasswordResetDoneView

):

    template_name="accounts/password_reset_done.html"
    
class TeacherPasswordResetConfirmView(

PasswordResetConfirmView

):

    template_name="accounts/password_reset_confirm.html"

    success_url=reverse_lazy(

        "password_reset_complete"

    )

class TeacherPasswordResetCompleteView(

PasswordResetCompleteView

):

    template_name="accounts/password_reset_complete.html"