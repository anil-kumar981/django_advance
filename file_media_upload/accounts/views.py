from django.shortcuts import redirect, render

from .models import UserProfile
from .forms import UserProfileForm
from django.contrib import messages

# Create your views here.
def upload_profile(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile uploaded successfully!')
            return redirect('profile_view')
        else:
            messages.error(request, 'Error uploading profile. Please check the form.')
    else:
        form = UserProfileForm()
    return render(request, 'upload_view.html', {'form': form})

def profile_view(request):
    profile= UserProfile.objects.last()  # Get the most recently uploaded profile
    return render(request, 'profile_view.html', {'profile': profile})