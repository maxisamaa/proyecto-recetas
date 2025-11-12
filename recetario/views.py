from django.shortcuts import render , redirect
from django.http import HttpResponse #importo para mostrar una respuesta de http
#funcionen que definen que mostrar al usuario 
from .models import Receta,EventoCulinario
from .formularios import FormularioDeContacto, FormularioDeEventos
from datetime import *

Recetas=[
        Receta(
    nombre="Tacos de pollo",
    descripcion="Deliciosos tacos de pollo sazonados con especias mexicanas.",
    ingredientes="Tortillas de maíz, pechuga de pollo, cebolla, pimiento, tomate, ajo, cilantro, limón, sal, pimienta.",
    instrucciones="1. Corta el pollo en tiras y sazónalo con sal, pimienta y especias.\n"
                  "2. Sofríe el pollo con cebolla, pimiento y ajo hasta dorar.\n"
                  "3. Calienta las tortillas.\n"
                  "4. Sirve el pollo dentro de las tortillas con tomate, cilantro y unas gotas de limón."
),
Receta(
    nombre="Spaghetti a la boloñesa",
    descripcion="Un clásico plato italiano con salsa de carne y tomate.",
    ingredientes="Spaghetti, carne molida, cebolla, ajo, zanahoria, apio, tomate triturado, aceite de oliva, sal, orégano.",
    instrucciones="1. Sofríe la cebolla, zanahoria, apio y ajo en aceite de oliva.\n"
                  "2. Agrega la carne molida y cocina hasta dorar.\n"
                  "3. Añade el tomate triturado, sal y orégano; cocina 20 min.\n"
                  "4. Hierve la pasta hasta al dente.\n"
                  "5. Sirve los spaghetti con la salsa boloñesa encima."
),
Receta(
    nombre="Ensalada César",
    descripcion="Refrescante ensalada con aderezo cremoso y crutones.",
    ingredientes="Lechuga romana, pechuga de pollo, pan tostado, queso parmesano, mayonesa, ajo, limón, anchoas (opcional).",
    instrucciones="1. Lava y corta la lechuga.\n"
                  "2. Cocina la pechuga de pollo a la plancha y corta en tiras.\n"
                  "3. Prepara el aderezo mezclando mayonesa, ajo, limón y anchoas.\n"
                  "4. Mezcla la lechuga con el pollo y el aderezo.\n"
                  "5. Agrega crutones y queso parmesano rallado."
),
Receta(
    nombre="Sopa de lentejas",
    descripcion="Sopa nutritiva y reconfortante con verduras y especias.",
    ingredientes="Lentejas, zanahoria, papa, cebolla, ajo, apio, tomate, laurel, sal, comino, aceite.",
    instrucciones="1. Lava las lentejas y resérvalas.\n"
                  "2. Sofríe cebolla, ajo, zanahoria, apio y tomate.\n"
                  "3. Agrega las lentejas y cubre con agua.\n"
                  "4. Añade laurel, comino y sal.\n"
                  "5. Cocina a fuego medio hasta que las lentejas estén tiernas.\n"
                  "6. Sirve caliente."
),
Receta(
    nombre="Brownies de chocolate",
    descripcion="Postre húmedo y dulce con intenso sabor a cacao.",
    ingredientes="Chocolate negro, mantequilla, azúcar, huevos, harina, cacao en polvo, nueces (opcional).",
    instrucciones="1. Derrite el chocolate con la mantequilla.\n"
                  "2. Bate los huevos con azúcar hasta espumar.\n"
                  "3. Mezcla con el chocolate derretido.\n"
                  "4. Agrega harina y cacao en polvo tamizados.\n"
                  "5. Vierte en un molde y hornea a 180°C por 25-30 min.\n"
                  "6. Deja enfriar y corta en cuadrados."
),

    ]

eventos = [
    EventoCulinario(
        nombre="Festival Gastronómico de Santiago",
        fecha=date(2025, 11, 15),
        ubicacion="Parque Bicentenario, Santiago"
    ),
    EventoCulinario(
        nombre="Feria del Chocolate y Repostería",
        fecha=date(2025, 12, 2),
        ubicacion="Centro Cultural Estación Mapocho"
    ),
    EventoCulinario(
        nombre="Encuentro Nacional de Cocina Chilena",
        fecha=date(2025, 11, 30),
        ubicacion="Centro de Convenciones de Valparaíso"
    ),
    EventoCulinario(
        nombre="Semana del Vino y la Cata Gourmet",
        fecha=date(2026, 1, 10),
        ubicacion="Viña Concha y Toro, Pirque"
    ),
    EventoCulinario(
        nombre="Feria Vegana y Sustentable 2025",
        fecha=date(2025, 12, 20),
        ubicacion="Parque Bustamante, Santiago"
    )
]

def home(request):
    #forloop.counter0
    contexto={"recetas":Recetas}
    return render(request,'home.html',contexto) #tambien hay que enviar la lista de recetas.

# falta funcion contacto y detalle receta.


def producto_funcion(request, indice):
    try:
        indice_int = int(indice)
        producto = Recetas[indice_int - 1]  # empieza desde 1
    except (IndexError, ValueError):
        # Redirige a una página de error personalizada
        return redirect('error_receta')

    contexto = {"producto": producto, "indice": indice}
    return render(request, "producto.html", contexto)

def error_receta(request):
    return render(request, 'error_receta.html')

def recetario(request):
    contexto={"recetas":Recetas}
    return render(request,'recetario.html',contexto)

def ListadeEventos(request):
    contexto={"eventos":eventos}
    return render(request,'eventos.html',contexto)

def contacto(request):
    #Detectar el tipo de petición
    if request.method == 'POST':
        #Recibir la información del formulario
        formulario = FormularioDeContacto(request.POST)
        #Revisar que los datos sean válidos
        if formulario.is_valid():
            #Procesar los datos
            #Cleaned Data: regresar la info sin espacio y con tipo de dato correcto
            nombre = formulario.cleaned_data['nombre']
            email = formulario.cleaned_data['email']
            asunto = formulario.cleaned_data['asunto']
            mensaje = formulario.cleaned_data['mensaje']
            subscripcion = formulario.cleaned_data['subscripcion']

            #Acción que quieres hacer con esos datos
            print("=======INFORMACION DEL FORMULARIO=======")
            print(nombre, email, asunto, mensaje, subscripcion)

            #redirección: 1.- Tenga una ruta definida
            #2.- función en vistas
            return redirect('contacto_exito') #Cambia la URL, voy a una nueva ruta

        else: #De lo contrario mostrar error
            return render(request, 'contacto.html', {'formulario': formulario})

    else: #Petición de tipo get
        formulario = FormularioDeContacto()
        return render(request, 'contacto.html', {'formulario': formulario})

def contacto_exito(request):
    return render(request, 'contacto_exito.html')
def registro_exito(request):
    return render(request, 'registro_exito.html')

def registrar_evento(request):
    if request.method == 'POST':
        evento_form = FormularioDeEventos(request.POST)
        if evento_form.is_valid() :
            # Aquí podrías guardar en la base de datos si tuvieras modelos
            nombre_evento = evento_form.cleaned_data['nombre']
            fecha_evento = evento_form.cleaned_data['fecha']
            ubicacion_evento = evento_form.cleaned_data['ubicacion']

            # Aquí podrías crear instancias en la base de datos, por ejemplo:
            # evento = Evento.objects.create(...)
            # Participante.objects.create(evento=evento, ...)
            evento_por_agregar=EventoCulinario(
            nombre=nombre_evento,
            fecha=fecha_evento,
            ubicacion=ubicacion_evento)
            eventos.append(evento_por_agregar)
            print("Evento registrado:", nombre_evento, fecha_evento, ubicacion_evento)
            return redirect('registroexitoso')
        else:
            return render(request,'registrar_evento.html',{'evento_form':evento_form})
    else:
        evento_form = FormularioDeEventos()
        return render(request, 'registrar_evento.html', {
            'evento_form': evento_form})
