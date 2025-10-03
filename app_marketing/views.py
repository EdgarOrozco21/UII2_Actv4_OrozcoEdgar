from django.shortcuts import render

def index(request):
    campanas = [
        {
            'nombre': 'Campaña de Verano 2024',
            'clientes': 1500,
            'ingresos_estimados': 25000
        },
        {
            'nombre': 'Oferta Black Friday',
            'clientes': 3000,
            'ingresos_estimados': 40000
        },
        {
            'nombre': 'Promoción Aniversario',
            'clientes': 1000,
            'ingresos_estimados': 18000
        }
    ]
    contexto = {'campanas': campanas}
    return render(request, 'index.html', contexto)


