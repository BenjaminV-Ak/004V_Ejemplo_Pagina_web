# Base de datos de vuelos
vuelos = [
    {"destino": "Arica", "precio": 45500, "descuento": 0.15, "horario": "08:30", "zona": "Norte"},
    {"destino": "Isla de Pascua", "precio": 250600, "descuento": 0.20, "horario": "06:45", "zona": "Insular"},
    {"destino": "Puerto Montt", "precio": 29990, "descuento": 0.10, "horario": "15:20", "zona": "Sur"},
    {"destino": "Punta Arenas", "precio": 55000, "descuento": 0.05, "horario": "22:10", "zona": "Austral"},
]

# 1. Generación de filas usando F-Strings para el reporte tabulado
filas_vuelos = ""
for v in vuelos:
    p_final = v['precio'] * (1 - v['descuento'])
    
    # Aplicando requerimientos: Redondeo, Alineación y Relleno
    # Usamos f-strings para preparar los datos antes de insertarlos en el HTML
    desc_txt = f"{v['descuento']:.0%}"
    precio_base = f"${v['precio']:,.0f}"
    precio_final = f"${p_final:,.0f}"

    filas_vuelos += f"""
    <tr class="hover:bg-blue-50 transition-colors border-b">
        <td class="p-4 font-medium text-slate-700">{v['zona']:<12}</td>
        <td class="p-4 font-bold text-blue-900">{v['destino']:<15}</td>
        <td class="p-4 text-center">{v['horario']:^10}</td>
        <td class="p-4 text-right text-slate-400 line-through">{precio_base:>12}</td>
        <td class="p-4 text-center">
            <span class="bg-orange-500 text-white px-2 py-1 rounded-full text-xs font-bold">
                {desc_txt:^7}
            </span>
        </td>
        <td class="p-4 text-right text-green-600 font-bold text-lg">{precio_final:>12}</td>
    </tr>
    """

# 2. Estructura Completa con Tailwind CSS (CDN)
html_final = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SkyChile - Panel de Precios</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-100 min-h-screen p-4 md:p-10">

    <div class="max-w-5xl mx-auto bg-white rounded-xl shadow-2xl overflow-hidden">
        <header class="bg-blue-900 p-8 text-white flex justify-between items-center">
            <div>
                <h1 class="text-3xl font-black tracking-tighter italic">SKYCHILE PRO</h1>
                <p class="text-blue-300">Reporte de Tarifas y Horarios Actualizados</p>
            </div>
            <div class="text-right hidden md:block">
                <p class="text-sm uppercase tracking-widest text-blue-400 font-bold">Santiago, 2026</p>
                <p class="text-xs">Actualizado: { '28/04/2026 21:12':>20 }</p>
            </div>
        </header>

        <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse">
                <thead>
                    <tr class="bg-slate-50 border-b-2 border-blue-900">
                        <th class="p-4 text-blue-900 font-bold uppercase text-xs">Zona</th>
                        <th class="p-4 text-blue-900 font-bold uppercase text-xs">Destino</th>
                        <th class="p-4 text-blue-900 font-bold uppercase text-xs text-center">Horario</th>
                        <th class="p-4 text-blue-900 font-bold uppercase text-xs text-right">Precio Base</th>
                        <th class="p-4 text-blue-900 font-bold uppercase text-xs text-center">Promoción</th>
                        <th class="p-4 text-blue-900 font-bold uppercase text-xs text-right">Total Final</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {filas_vuelos}
                </tbody>
            </table>
        </div>

        <footer class="p-6 bg-slate-50 text-slate-500 text-xs flex justify-between italic">
            <p>Generado por Sistema de Tickets F-String Professional Edition</p>
            <p>© 2026 Agencia de Viajes Chile</p>
        </footer>
    </div>

</body>
</html>
"""

# Guardar el archivo final
with open("mi_pagina_viajes.html", "w", encoding="utf-8") as f:
    f.write(html_final)

print("¡Página generada con éxito! Abre 'mi_pagina_viajes.html' en tu navegador.")