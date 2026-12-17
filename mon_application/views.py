from django.shortcuts import render
from mon_application.models import Etablissement
from.forms import EtablissementForm
from django.shortcuts import redirect 


# Create your views here.

def list(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html' ,{'etablissements':etablissements})

def detail_etablissement(request,id):
    etablissement = Etablissement.objects.get(id=id)
    context = {
        'etablissement' : etablissement
   }
    return render(request, 'detail_etablissement.html', context)
def home(request):
    return render(request, 'home.html')

#def creer_etablissement(request):
 #   if request.method == 'POST':
 #       form = EtablissementForm(request.POST)
#
 #       if form.Is_valid():
  #          nom = form.cleaned_data['nom']
   #         catagorie = form.cleaned_data['catagorie']
    #        etablissement = Etablissement(nom=nom, catagorie=catagorie)
     #       etablissement.save()
      #      return redirect('etablissement_list')
    #else:
     #   form= EtablissementForm()
    #return render(request,'creer_etablissement.html', {'form': form})

def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)
        if form.Is_valid():
            etablissement = form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()

   
