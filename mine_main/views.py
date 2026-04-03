from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import About, BlogPost, ContactMessage, Project, Service, Skill


def home(request):
    about = About.objects.filter(is_active=True).first()
    skills = Skill.objects.all()[:8]
    projects = Project.objects.all()[:6]
    services = Service.objects.filter(is_active=True)[:6]
    posts = BlogPost.objects.filter(is_published=True)[:3]
    return render(
        request,
        "home.html",
        {
            "about": about,
            "skills": skills,
            "projects": projects,
            "services": services,
            "posts": posts,
        },
    )


def about(request):
    about_data = About.objects.filter(is_active=True).first()
    return render(request, "about.html", {"about": about_data})


def skills(request):
    skills_list = Skill.objects.all()
    return render(request, "skills.html", {"skills": skills_list})


def projects(request):
    projects_list = Project.objects.all()
    return render(request, "projects.html", {"projects": projects_list})


def services(request):
    services_list = Service.objects.filter(is_active=True)
    return render(request, "services.html", {"services": services_list})


def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True)
    return render(request, "blog_list.html", {"posts": posts})


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    return render(request, "blog_detail.html", {"post": post})


def contact(request):
    success = False
    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()
        if full_name and email and message:
            ContactMessage.objects.create(
                full_name=full_name,
                email=email,
                subject=subject,
                message=message,
            )
            success = True
            return redirect("contact_thanks")
    return render(request, "contact.html", {"success": success})


def contact_thanks(request):
    return render(request, "contact_thanks.html")
