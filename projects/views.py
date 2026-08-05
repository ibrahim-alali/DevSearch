from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator

from .models import Project
from .forms import projectform, ReviewForm

def projects(request):
    search_query = request.GET.get('q', '')

    projects = Project.objects.distinct().filter(
        Q(title__icontains=search_query) |
        Q(tags__name__icontains=search_query)
    ).order_by('-created')

    paginator = Paginator(projects, 6)
    page = request.GET.get('page')
    projects = paginator.get_page(page)

    context = {'projects': projects, 'search_query': search_query}
    return render(request, 'projects/projects.html', context)

def project(request, pk):
    projectobj = Project.objects.get(id=pk)
    form = ReviewForm()
    already_reviewed = False

    if request.user.is_authenticated:
        already_reviewed = projectobj.review_set.filter(owner=request.user.profile).exists()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to leave a review')
            return redirect('login')

        if already_reviewed:
            messages.error(request, 'You have already reviewed this project')
        else:
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.project = projectobj
                review.owner = request.user.profile
                review.save()
                messages.success(request, 'Your review has been added')
                return redirect('project', pk=projectobj.id)

    context = {'project': projectobj, 'form': form, 'already_reviewed': already_reviewed}
    return render(request, 'projects/single-project.html', context)

@login_required(login_url="login")
def createproject(request):
    profile = request.user.profile
    form = projectform()

    if request.method == 'POST':
        form = projectform(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = profile
            project.save()
            form.save_m2m()
            return redirect('account')

    context = {'form': form}
    return render(request, "projects/project_form.html", context)

@login_required(login_url="login")
def updateproject(request, pk):
    profile = request.user.profile
    project = Project.objects.get(id=pk)

    if project.owner != profile:
        messages.error(request, 'You are not allowed to edit this project')
        return redirect('projects')

    form = projectform(instance=project)

    if request.method == 'POST':
        form = projectform(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            return redirect('account')

    context = {'form': form}
    return render(request, "projects/project_form.html", context)

@login_required(login_url="login")
def deleteproject(request, pk):
    profile = request.user.profile
    project = Project.objects.get(id=pk)

    if project.owner != profile:
        messages.error(request, 'You are not allowed to delete this project')
        return redirect('projects')

    if request.method == 'POST':
        project.delete()
        return redirect('account')
    context = {'object': project}
    return render(request, 'projects/delete_template.html', context)