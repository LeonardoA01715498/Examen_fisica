import math

GRAVEDAD = 9.81  
MASA_PELOTA = 0.045  
ANGULO_LANZAMIENTO = math.radians(45)  
COEFICIENTE_RESTITUCION = 0.6 

def main():
    print("¡Bienvenido al Simulador de Golf!")
    print(f"Ángulo de lanzamiento: {math.degrees(ANGULO_LANZAMIENTO):.2f}°")
    print(f"Masa de la pelota: {MASA_PELOTA:.3f} kg")

    while True:
        try:
            fuerza_aplicada = float(input("\nIngresa la FUERZA (N) que aplicarás a la pelota (ej: 100 - 500 N): "))
            if fuerza_aplicada <= 0:
                print("La fuerza debe ser positiva. Inténtalo de nuevo.")
                continue
            break
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número.")
    TIEMPO_CONTACTO_IMPULSO = 0.005

    # Calcular el impulso
    # Impulso = Fuerza * Intervalo de tiempo
    impulso = fuerza_aplicada * TIEMPO_CONTACTO_IMPULSO
    print(f"Impulso (J) aplicado: {impulso:.3f} N·s")
    # Calcular velocidad inicial
    # Impulso  = cambio en "mv"
    velocidad_inicial = impulso / MASA_PELOTA
    print(f"Velocidad Inicial (v_0): {velocidad_inicial:.2f} m/s")
    #Trabajo realizado sobre la pelota
    # Trabajo = Cambio en Energía Cinética
    # K = 1/2 * m * v^2
    # K_inificial = 0 (en reposo)
    # K_final = 1/2 * m * v_0^2
    trabajo_hecho = 0.5 * MASA_PELOTA * (velocidad_inicial ** 2)
    print(f"Trabajo (W) realizado: {trabajo_hecho:.2f} Joules (J)")
    # Distancia alcanzada por la pelota
    # Descomponer la velocidad inicial en sus componentes
    v0_x = velocidad_inicial * math.cos(ANGULO_LANZAMIENTO)
    v0_y = velocidad_inicial * math.sin(ANGULO_LANZAMIENTO)
    # Tiempo Total de Vuelo (en una zona plana)
    # t = 2 * v0_y / g
    tiempo_vuelo = 2 * v0_y / GRAVEDAD
    # Distancia horizontal alcanzada (coordenada x)
    # R = v0_x * t
    distancia_alcanzada = v0_x * tiempo_vuelo
    print(f"\nResultado del Vuelo")
    print(f"Tiempo total de vuelo: {tiempo_vuelo:.2f} s")
    print(f"Distancia (R) alcanzada: {distancia_alcanzada:.2f} metros")
    # Choque con el suelo (inelástico)
    # La velocidad horizontal (v_x) se mantiene constante (ignorando resistencia del aire)
    # La velocidad vertical (v_y) es la misma que v0_y, pero dirigida hacia abajo (es negativa)
    v_impacto_x = v0_x
    v_impacto_y = -v0_y
    # Velocidad total de impacto con el suelo
    v_impacto_magnitud = math.sqrt(v_impacto_x**2 + v_impacto_y**2)
    # Velocidad vertical ddespués del choque
    v_despues_y = COEFICIENTE_RESTITUCION * abs(v_impacto_y)
    # Cambio en la velocidad vertical
    # deltav_y = v_final - v_inicial = v_despues_y - v_impacto_y
    delta_v_y = v_despues_y - v_impacto_y
    impulso_choque = MASA_PELOTA * delta_v_y
    # Pérdida de Energía Cinética (ΔK_pérdida) durante el Choque
    # K_antes = 1/2 * m * v_impacto_magnitud^2
    K_antes = 0.5 * MASA_PELOTA * v_impacto_magnitud**2
    # K_despues = 1/2 * m * (v_impacto_x^2 + v_despues_y^2)
    K_despues = 0.5 * MASA_PELOTA * (v_impacto_x**2 + v_despues_y**2)
    perdida_energia_choque = K_antes - K_despues
    print(f"\nInformación del Choque (Impacto con el Suelo)")
    print(f"Velocidad de Impacto: {v_impacto_magnitud:.2f} m/s")
    print(f"Impulso del Choque (Vertical, J_choque): {impulso_choque:.3f} N·s")
    print(f"Pérdida de Energía Cinética (Choque Inelástico): {perdida_energia_choque:.2f} J")
    # Conservación de Energía
    # Energía total inicial = Trabajo realizado sobre la pelota
    E_inicial = trabajo_hecho 
    # Energía total final
    # La energía potencial es 0 en el suelo.
    # La energía cinética es 1/2 * m * v_impacto_magnitud^2
    E_final_antes_choque = K_antes 
    # la energía total (Potencial + Cinética) se conserva.
    diferencia_energia = E_inicial - E_final_antes_choque
    print(f"\nVerificación de la Conservación de Energía (Vuelo)")
    print(f"Energía Total Inicial (K): {E_inicial:.2f} J")
    print(f"Energía Total Final (K + U=0): {E_final_antes_choque:.2f} J")
    print(f"Diferencia (Idealmente 0): {diferencia_energia:.4f} J (Se conserva en vuelo)")
    jugar_nuevamente = input("\n¿Deseas simular otro golpe? (s/n): ").strip().lower()
    if jugar_nuevamente == 's':
        main()
    else:
        print("¡Gracias por jugar al Simulador de Golf de un Solo Golpe! ¡Hasta luego!")
main()

