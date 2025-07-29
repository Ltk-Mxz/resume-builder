from django.urls import path
from .views import home, generate_resume  # Vues existantes
from .views import login_view, register_view, logout_view
from .views import saved_resumes
from .views import view_resume, edit_resume, delete_resume

urlpatterns = [
    path('', home, name='index'),
    path('resume/', generate_resume, name='resume'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('mes-cv/', saved_resumes, name='saved_resumes'),
    path('resume/view/', view_resume, name='view_resume'),
    path('resume/edit/<int:resume_id>/', edit_resume, name='edit_resume'),
    path('resume/delete/<int:resume_id>/', delete_resume, name='delete_resume'),
]
