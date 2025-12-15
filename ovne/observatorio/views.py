from django.shortcuts import render
from django.core.paginator import Paginator
from controller.models import Videos, Materias, TextosMaterias, ImagensMaterias, Noticias


def home(request):
    materias = Materias.objects.all().order_by('-id')
    materias_pagination = Paginator(materias, 3)
    pagina_materia = materias_pagination.get_page(1)

    materia1 = False
    materia2 = False
    materia3 = False

    if pagina_materia.object_list.count() > 0:
        quant_materia = (pagina_materia.end_index() - pagina_materia.start_index())

        if quant_materia == 0:
            materia1 = pagina_materia.object_list[0]
        if quant_materia == 1:
            materia1 = pagina_materia.object_list[0]
            materia2 = pagina_materia.object_list[1]
        if quant_materia == 2:
            materia1 = pagina_materia.object_list[0]
            materia2 = pagina_materia.object_list[1]
            materia3 = pagina_materia.object_list[2]

    noticias = Noticias.objects.all().order_by('-id')
    noticias_paginator = Paginator(noticias, 3)
    pagina_noticia = noticias_paginator.get_page(1)

    noticia1 = False
    noticia2 = False
    noticia3 = False

    if pagina_noticia.object_list.count() > 0:
        quant_noticia = (pagina_noticia.end_index() - pagina_noticia.start_index())

        if quant_noticia == 0:
            noticia1 = pagina_noticia.object_list[0]
        if quant_noticia == 1:
            noticia1 = pagina_noticia.object_list[0]
            noticia2 = pagina_noticia.object_list[1]
        if quant_noticia == 2:
            noticia1 = pagina_noticia.object_list[0]
            noticia2 = pagina_noticia.object_list[1]
            noticia3 = pagina_noticia.object_list[2]

    context = {
        "materia1": materia1,
        "materia2": materia2,
        "materia3": materia3,
        "noticia1": noticia1,
        "noticia2": noticia2,
        "noticia3": noticia3,
    }

    return render(request, 'homepage.html', context)

def noticia(request):
    if request.GET.get('search'):
        search = request.GET.get('search')

        if request.GET.get('filtro'):
            filtro = request.GET.get('filtro')
            if filtro == 'Recentes':   
               materias = Materias.objects.filter(titulo__icontains=search).order_by('-id')

            elif filtro == 'Antigos':
                materias = Materias.objects.filter(titulo__icontains=search).order_by('id')

            elif filtro == 'A-Z': 
                materias = Materias.objects.filter(titulo__icontains=search).order_by('titulo')
            
            elif filtro == 'Z-A':
                materias = Materias.objects.filter(titulo__icontains=search).order_by('-titulo')
        else:
            materias = Materias.objects.filter(titulo__icontains=search)
            
        materias_pagination = Paginator(materias, 3)
        numemro_pagina = request.GET.get('page')
        pagina = materias_pagination.get_page(numemro_pagina)
        return render(request, 'noticias.html', {'pagina': pagina})
    
    elif request.GET.get('filtro'):
        filtro = request.GET.get('filtro')

        if filtro == 'Recentes':   
            materias = Materias.objects.all().order_by('-id')

        elif filtro == 'Antigos':
            materias = Materias.objects.all().order_by('id')

        elif filtro == 'A-Z': 
            materias = Materias.objects.all().order_by('titulo')
        
        elif filtro == 'Z-A':
            materias = Materias.objects.all().order_by('-titulo')

        materias_pagination = Paginator(materias, 3)
        numemro_pagina = request.GET.get('page')
        pagina = materias_pagination.get_page(numemro_pagina)
        return render(request, 'noticias.html', {'pagina': pagina})
    else:
        materias = Materias.objects.all().order_by('-id')
        materias_pagination = Paginator(materias, 3)
        numemro_pagina = request.GET.get('page')
        pagina = materias_pagination.get_page(numemro_pagina)
        return render(request, 'noticias.html', {'pagina': pagina})

def view_noticia(request, titulo, id):
    materia = Materias.objects.get(id=id)
    if materia.titulo == titulo:
        textos = TextosMaterias.objects.filter(materia=materia)
        imagens = ImagensMaterias.objects.filter(materia=materia)
        materias = Materias.objects.exclude(id=id)
        context = {
            'materias': materias,
            'materia': materia,
            'textos': textos,
            'imagens': imagens
        }
        return render(request, 'view_noticia.html', context)

def video(request):
    if request.GET.get('search'):
        search = request.GET.get('search')

        if request.GET.get('filtro'):
            filtro = request.GET.get('filtro')
            if filtro == 'Recentes':   
               videos = Videos.objects.filter(titulo__icontains=search).order_by('-id')

            elif filtro == 'Antigos':
                videos = Videos.objects.filter(titulo__icontains=search).order_by('id')

            elif filtro == 'A-Z': 
                videos = Videos.objects.filter(titulo__icontains=search).order_by('titulo')
            
            elif filtro == 'Z-A':
                videos = Videos.objects.filter(titulo__icontains=search).order_by('-titulo')
        else:
            videos = Videos.objects.filter(titulo__icontains=search)
            
        videos_pagination = Paginator(videos, 3)
        numero_pagina = request.GET.get('page')
        pagina = videos_pagination.get_page(numero_pagina)
        return render(request, 'videos.html', {'pagina': pagina})
    
    elif request.GET.get('filtro'):
        filtro = request.GET.get('filtro')

        if filtro == 'Recentes':   
            videos = Videos.objects.all().order_by('-id')

        elif filtro == 'Antigos':
            videos = Videos.objects.all().order_by('id')

        elif filtro == 'A-Z': 
            videos = Videos.objects.all().order_by('titulo')
        
        elif filtro == 'Z-A':
            videos = Videos.objects.all().order_by('-titulo')

        videos_pagination = Paginator(videos, 3)
        numero_pagina = request.GET.get('page')
        pagina = videos_pagination.get_page(numero_pagina)
        return render(request, 'videos.html', {'pagina': pagina})
    else:
        videos = Videos.objects.all().order_by('-id')
        videos_pagination = Paginator(videos, 3)
        numero_pagina = request.GET.get('page')
        pagina = videos_pagination.get_page(numero_pagina)
        return render(request, 'videos.html', {'pagina': pagina})

def play_video(request, titulo, id):
    video = Videos.objects.get(id=id)
    if video.titulo == titulo:
        videos_all = Videos.objects.exclude(id=id).order_by('-id')
        videos_pagination = Paginator(videos_all, 5)
        numero_pagina = 1
        videos = videos_pagination.get_page(numero_pagina)
        context = {
            'videos': videos,
            'video': video
        }
        return render(request, 'play_video.html', context)

def sobre(request):
    return render(request, 'sobre.html')



