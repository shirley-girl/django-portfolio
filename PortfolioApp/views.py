from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .models import (
    About, Education, SkillCategory, Experience, Project, Certificate, ContactMessage
)

def home(request):
    # Handle contact form submission since it's a single page
    if request.method == 'POST' and 'message' in request.POST:
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message']
            )
            messages.success(request, 'Thank you! Your message has been sent. I will get back to you soon.')
            return redirect('home#contact')  # Redirect to contact section
    else:
        form = ContactForm()

    # Query all content
    about = About.objects.first()
    education = Education.objects.all().order_by('-end_year')
    categories = SkillCategory.objects.prefetch_related('skills').all()
    experiences = Experience.objects.all().order_by('-start_date')
    projects = Project.objects.all().order_by('-is_featured', '-created_at')
    certificates = Certificate.objects.all().order_by('-year', '-created_at')

    context = {
        'page_title': 'Home',
        'about': about,
        'education': education,
        'categories': categories,
        'experiences': experiences,
        'projects': projects,
        'certificates': certificates,
        'github_url': 'https://github.com/shirley-girl',
        'form': form,  # For contact form
    }
    return render(request, 'PortfolioApp/home.html', context)