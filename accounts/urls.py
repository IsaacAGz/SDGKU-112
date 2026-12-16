from django.urls import path
from .views import (
    CustomLoginView,
    CustomLogoutView,
    SignUpView,
    CustomPasswordChangeView,
    CustomPasswordChangeDoneView,
    CustomPasswordResetView,
    CustomPasswordResetDoneView,
    CustomResetConfirmView,
    CustomResetCompleteView
)

urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("change_password/", CustomPasswordChangeView.as_view(), name="change_password"),
    path("change_password/done/", CustomPasswordChangeDoneView.as_view(), name="change_password_done"),
    path("password_reset/", CustomPasswordResetView.as_view(), name="password_reset"),
    path("password_reset/done/", CustomPasswordResetDoneView.as_view(), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", CustomResetConfirmView.as_view(), name="password_reset_confirm"),
    path("reset/done/", CustomResetCompleteView.as_view(), name="password_reset_complete"),
]