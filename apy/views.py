from django.shortcuts import render,redirect
from .forms import EvaluarForm
from django.core.files.storage import FileSystemStorage
import os
from django.conf import settings



def inicio(request):
    return render(request, 'inicio.html')

def evaluar(request):
    indice_calidad = None  # Inicial
    if request.method == "POST":
        form = EvaluarForm(request.POST)
        if form.is_valid():
            # Obtener valores del formulario
            metricas = form.cleaned_data

            # Pesos (suma = 1)
            pesos = {
                "funcionalidad": 0.2,
                "confiabilidad": 0.2,
                "mantenibilidad": 0.15,
                "usabilidad": 0.15,
                "eficiencia": 0.15,
                "cobertura": 0.15
            }

            # Calcular índice
            indice_calidad = sum(metricas[m] * pesos[m] for m in metricas)
    else:
        form = EvaluarForm()

    return render(request, "evaluar.html", {"form": form, "indice_calidad": round(indice_calidad, 2) if indice_calidad else None})

def video(request):
    videos = []
    media_path = os.path.join(settings.MEDIA_ROOT, 'videos')

    # Crear carpeta si no existe
    if not os.path.exists(media_path):
        os.makedirs(media_path)

    # Subir video
    if request.method == 'POST' and request.FILES.get('video'):
        video_file = request.FILES['video']
        fs = FileSystemStorage(location=media_path)
        fs.save(video_file.name, video_file)
        return redirect('video')  # Redirige para refrescar la página y mostrar el nuevo video

    # Listar videos existentes
    for filename in os.listdir(media_path):
        videos.append(os.path.join(settings.MEDIA_URL, 'videos', filename))

    return render(request, 'video.html', {'videos': videos})