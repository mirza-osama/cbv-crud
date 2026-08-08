from django.urls import path

from .views import TeacherSignup, TeacherLoginView, Dashboardview, TeacherLogoutView, TeacherProfileUpdateView, TeacherPasswordDoneView, TeacherPasswordChangeView, TeacherPasswordResetView, TeacherPasswordResetDoneView, TeacherPasswordResetConfirmView, TeacherPasswordResetCompleteView

urlpatterns = [

    path(

        "signup/",

        TeacherSignup.as_view(),

        name="teacher_signup"

    ),
    path(
        "login/",
        TeacherLoginView.as_view(),
        name="teacher_login"
    ),
    path(

    "dashboard/",

    Dashboardview.as_view(),

    name="dashboard"

),
    
    path(

    "logout/",

    TeacherLogoutView.as_view(),

    name="teacher_logout"

),
    path(

    "profile/",

    TeacherProfileUpdateView.as_view(),

    name="teacher_profile"

),
    
    path(

"change-password/",

TeacherPasswordChangeView.as_view(),

name="password_change"

),
    path(

"password-changed/",

TeacherPasswordDoneView.as_view(),

name="password_change_done"

),
    path(
    "forgot-password/",
    TeacherPasswordResetView.as_view(),
    name="password_reset"
),
    path(
    "forgot-password/done/",
    TeacherPasswordResetDoneView.as_view(),
    name="password_reset_done"
),
    path(
    "reset/<uidb64>/<token>/",
    TeacherPasswordResetConfirmView.as_view(),
    name="password_reset_confirm"
),
    path(
    "reset-complete/",
    TeacherPasswordResetCompleteView.as_view(),
    name="password_reset_complete"
),

]