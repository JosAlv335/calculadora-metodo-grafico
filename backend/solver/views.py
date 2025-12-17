import json
import numpy as np
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import math

def get_intersection(eq1, eq2):
    """
    Resuelve el sistema de ecuaciones para dos líneas:
    a1*x + b1*y = c1
    a2*x + b2*y = c2
    """
    A = np.array([[eq1['a'], eq1['b']], [eq2['a'], eq2['b']]])
    B = np.array([eq1['c'], eq2['c']])
    
    try:
        sol = np.linalg.solve(A, B)
        return sol[0], sol[1] # x, y
    except np.linalg.LinAlgError:
        return None # Líneas paralelas

def is_feasible(point, constraints):
    x, y = point
    # Tolerancia pequeña para errores de punto flotante
    tol = 1e-9 
    if x < -tol or y < -tol: return False # Restricciones de no negatividad
    
    for c in constraints:
        val = c['a'] * x + c['b'] * y
        if val > c['c'] + tol: # Asumiendo Ax + By <= C
            return False
    return True

def sort_vertices(vertices):
    """Ordena los vértices en sentido horario para dibujar el polígono correctamente"""
    if not vertices: return []
    # Calcular centroide
    cx = sum(p[0] for p in vertices) / len(vertices)
    cy = sum(p[1] for p in vertices) / len(vertices)
    # Ordenar por ángulo
    return sorted(vertices, key=lambda p: math.atan2(p[1]-cy, p[0]-cx))

@csrf_exempt
def solve_lp(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Must be POST'}, status=400)

    data = json.loads(request.body)
    # Ejemplo de entrada: constraints = [{'a':1, 'b':2, 'c':10}, ...]
    user_constraints = data.get('constraints', [])
    obj_func = data.get('objective', {'x': 0, 'y': 0}) # Z = ax + by

    # Definir un límite grande para visualización (Big M)
    MAX_LIMIT = 1000 

    # 1. Agregar restricciones de ejes (x>=0, y>=0) Y las fronteras artificiales
    # Las fronteras artificiales son: x <= 1000  y  y <= 1000
    # Matemáticamente: 1x + 0y <= 1000  y  0x + 1y <= 1000
    artificial_bounds = [
        {'a': 1, 'b': 0, 'c': MAX_LIMIT, 'type': 'artificial'}, # Límite derecho
        {'a': 0, 'b': 1, 'c': MAX_LIMIT, 'type': 'artificial'}  # Límite superior
    ]
    
    # Combinamos: Tus restricciones + Ejes + Fronteras Artificiales
    all_lines = user_constraints + [
        {'a': 1, 'b': 0, 'c': 0, 'type': 'axis'}, 
        {'a': 0, 'b': 1, 'c': 0, 'type': 'axis'}
    ] + artificial_bounds

    intersections = []
    feasible_points = []
    infeasible_points = []

    # 2. Encontrar intersecciones de CADA par de líneas
    for i in range(len(all_lines)):
        for j in range(i + 1, len(all_lines)):
            pt = get_intersection(all_lines[i], all_lines[j])
            
            if pt is not None:
                point_data = {'x': pt[0], 'y': pt[1]}
                
                if is_feasible(pt, user_constraints):
                    point_data['type'] = 'feasible'
                    point_data['z'] = obj_func['x'] * pt[0] + obj_func['y'] * pt[1]
                    feasible_points.append(point_data)
                else:
                    # --- NUEVO CÓDIGO AQUÍ ---
                    # Si el punto es INFACTIBLE y viene de una línea artificial, lo ignoramos.
                    # Esto evita que el gráfico se aleje (zoom out) innecesariamente.
                    line1_is_artificial = all_lines[i].get('type') == 'artificial'
                    line2_is_artificial = all_lines[j].get('type') == 'artificial'
                    
                    if line1_is_artificial or line2_is_artificial:
                        continue 
                    # -------------------------

                    point_data['type'] = 'infeasible'
                    infeasible_points.append(point_data)

    # 3. Eliminar duplicados y ordenar para el polígono
    # (Usamos un set de tuplas para filtrar duplicados cercanos)
    unique_feasible = []
    seen = set()
    for p in feasible_points:
        # Redondear para evitar duplicados por decimales
        pt_tuple = (round(p['x'], 5), round(p['y'], 5))
        if pt_tuple not in seen:
            seen.add(pt_tuple)
            unique_feasible.append([p['x'], p['y']])

    polygon_coords = sort_vertices(unique_feasible)
    
    # Evaluar Soluciones
    # 4. Evaluar Soluciones (Max o Min)
    best_z = None # Inicializar
    optimal_solutions = []
    
    # Leemos qué pide el usuario ('max' o 'min') - Por defecto 'max'
    opt_type = data.get('optimization_type', 'max') 

    if unique_feasible:
        # Calculamos Z para cada vértice
        vals = [obj_func['x']*p[0] + obj_func['y']*p[1] for p in polygon_coords]
        
        if opt_type == 'min':
            best_z = min(vals) # <--- EL CAMBIO MÁGICO
        else:
            best_z = max(vals) # Lo que ya tenías
            
        # Encontramos los puntos que coinciden con ese mejor Z
        optimal_solutions = [p for p, v in zip(polygon_coords, vals) if abs(v - best_z) < 1e-9]

    response = {
        'feasible_region': polygon_coords,
        'intersections': feasible_points + infeasible_points, # ¡Recuerda mantener tu filtro de basura aquí!
        'optimal_solution': optimal_solutions,
        'solution_count': 'Infinitas' if len(optimal_solutions) > 1 else len(optimal_solutions),
        'max_z': best_z # Puedes cambiar la clave a 'optimal_z' si quieres ser más purista
    }

    return JsonResponse(response)