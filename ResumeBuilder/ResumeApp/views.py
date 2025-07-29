from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import Resume, Skill, Education, Project
from datetime import datetime

def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bienvenue {username} !')
                return redirect('index')
            else:
                messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Votre compte a été créé avec succès !')
            return redirect('index')
        else:
            messages.error(request, 'Il y a eu des erreurs dans le formulaire. Veuillez les corriger.')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'Vous avez été déconnecté avec succès.')
    return redirect('login')

@login_required(login_url='login')
def home(request):
    # Affiche la liste des CV sauvegardés sur la page d'accueil
    resumes = Resume.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'saved_resumes.html', {'resumes': resumes})

@login_required(login_url='login')
def generate_resume(request):
    if request.method == 'POST':
        # Créer le CV
        resume = Resume.objects.create(
            user=request.user,
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            about=request.POST.get('about', '')
        )

        # Ajouter les compétences
        skills = request.POST.getlist('skills[]')
        for skill in skills:
            if skill.strip():
                Skill.objects.create(
                    resume=resume,
                    name=skill,
                    level='Intermédiaire'
                )

        # Ajouter l'éducation
        degrees = request.POST.getlist('degrees[]')
        colleges = request.POST.getlist('colleges[]')
        years = request.POST.getlist('years[]')
        
        current_year = datetime.now().year
        
        for degree, college, year in zip(degrees, colleges, years):
            if degree.strip() and college.strip():
                try:
                    year_value = int(year) if year.strip() else current_year
                    Education.objects.create(
                        resume=resume,
                        institution=college,
                        degree=degree,
                        start_date=f"{year_value}-01-01"
                    )
                except ValueError:
                    Education.objects.create(
                        resume=resume,
                        institution=college,
                        degree=degree,
                        start_date=f"{current_year}-01-01"
                    )

        # Ajouter les projets
        projects = request.POST.getlist('projects[]')
        descriptions = request.POST.getlist('descriptions[]')
        
        for project, description in zip(projects, descriptions):
            if project.strip():
                Project.objects.create(
                    resume=resume,
                    title=project,
                    description=description or '',
                    start_date=f"{current_year}-01-01"
                )

        # Préparer le contexte pour l'affichage
        context = {
            'resume': resume,
            'skills': resume.skills.all(),
            'education': resume.education.all(),
            'projects': resume.projects.all(),
            'saved': True,  # Pour afficher le bouton "Sauvegarder" ou message
        }
        
        messages.success(request, 'Votre CV a été généré avec succès !')
        return render(request, 'resume.html', context)
    
    # Afficher le formulaire vide en GET
    context = {
        'edit_mode': False,
        'skills': [],
        'education': [],
        'projects': [],
    }
    return render(request, 'index.html', context)

@login_required(login_url='login')
def saved_resumes(request):
    resumes = Resume.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'saved_resumes.html', {'resumes': resumes})

@login_required(login_url='login')
def view_resume(request):
    resume_id = request.GET.get('resume_id')
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    context = {
        'resume': resume,
        'skills': resume.skills.all(),
        'education': resume.education.all(),
        'projects': resume.projects.all(),
        'saved': True,
    }
    return render(request, 'resume.html', context)

@login_required(login_url='login')
def edit_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    if request.method == 'POST':
        resume.name = request.POST.get('name', '')
        resume.email = request.POST.get('email', '')
        resume.phone = request.POST.get('phone', '')
        resume.about = request.POST.get('about', '')
        resume.save()

        # Supprimer les anciennes entrées
        resume.skills.all().delete()
        resume.education.all().delete()
        resume.projects.all().delete()

        # Ajouter les nouvelles compétences
        skills = request.POST.getlist('skills[]')
        for skill in skills:
            if skill.strip():
                Skill.objects.create(resume=resume, name=skill, level='Intermédiaire')

        # Ajouter l'éducation
        degrees = request.POST.getlist('degrees[]')
        colleges = request.POST.getlist('colleges[]')
        years = request.POST.getlist('years[]')
        current_year = datetime.now().year
        for degree, college, year in zip(degrees, colleges, years):
            if degree.strip() and college.strip():
                try:
                    year_value = int(year) if year.strip() else current_year
                    Education.objects.create(
                        resume=resume,
                        institution=college,
                        degree=degree,
                        start_date=f"{year_value}-01-01"
                    )
                except ValueError:
                    Education.objects.create(
                        resume=resume,
                        institution=college,
                        degree=degree,
                        start_date=f"{current_year}-01-01"
                    )

        # Ajouter les projets
        projects = request.POST.getlist('projects[]')
        descriptions = request.POST.getlist('descriptions[]')
        for project, description in zip(projects, descriptions):
            if project.strip():
                Project.objects.create(
                    resume=resume,
                    title=project,
                    description=description or '',
                    start_date=f"{current_year}-01-01"
                )

        messages.success(request, 'CV modifié avec succès !')
        return redirect('saved_resumes')

    # Pré-remplir le formulaire avec les données existantes
    context = {
        'resume': resume,
        'skills': resume.skills.all(),
        'education': resume.education.all(),
        'projects': resume.projects.all(),
        'edit_mode': True,
    }
    return render(request, 'index.html', context)

@login_required(login_url='login')
def delete_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    if request.method == 'POST':
        resume.delete()
        messages.success(request, 'CV supprimé avec succès.')
        return redirect('saved_resumes')
    messages.error(request, 'Méthode non autorisée.')
    return redirect('saved_resumes')
