import math
def generar_numeros(semilla, a, c, m, n):
    numeros = []
    x = semilla
    for _ in range(n):
x = (a * x + c) % m
        numeros.append(x / m)
    return numeros
def prueba_promedios(nums):
    n = len(nums)
    promedio = sum(nums) / n
    z = (promedio - 0.5) * math.sqrt(12 * n)
    pasa = abs(z) < 1.96
    return pasa, z
def prueba_frecuencias(nums):
    n = len(nums)
k= 5
esperado = n / k observado = [0] * k for u in nums:
        idx = min(int(u * k), k - 1)
        observado[idx] += 1
    chi2 = sum(((o - esperado) ** 2) / esperado for o in observado)
    pasa = chi2 < 9.488 
    return pasa, chi2
def prueba_corridas(nums):
    n = len(nums)
    signos = [1 if nums[i] > nums[i-1] else 0 for i in range(1, n)]
    corridas = 1 + sum(1 for i in range(1, len(signos)) if signos[i] != signos[i-1])
    mu = (2 * n - 1) / 3
    sigma = math.sqrt((16 * n - 29) / 90)
    z = (corridas - mu) / sigma
    pasa = abs(z) < 1.96
    return pasa, z
def prueba_poquer(nums):
    n = len(nums)
    categorias = [0] * 7
    for u in nums:
        
        s = f"{u:.5f}"[2:7].ljust(5, '0')
        conteos = list(map(s.count, set(s)))
        conteos.sort(reverse=True)
        if conteos == [1,1,1,1,1]: categorias[0] += 1
        elif conteos == [2,1,1,1]: categorias[1] += 1
        elif conteos == [2,2,1]: categorias[2] += 1
        elif conteos == [3,1,1]: categorias[3] += 1
        elif conteos == [3,2]: categorias[4] += 1
        elif conteos == [4,1]: categorias[5] += 1
        elif conteos == [5]: categorias[6] += 1
probabilidades = [0.3024, 0.5040, 0.1080, 0.0720, 0.0090, 0.0045, 0.0001]
chi2 = 0
Página 2
for i in range(7):
        esperado = n * probabilidades[i]
        if esperado > 0:
            chi2 += ((categorias[i] - esperado) ** 2) / esperado
    pasa = chi2 < 12.592
    return pasa, chi2
def main():

    M = 4294967296  
    a = 1664525
    c = 1013904223
    semilla = 12345
    N = 1000
    nums = generar_numeros(semilla, a, c, M, N)
    p_prom, z_prom = prueba_promedios(nums)
    p_frec, c_frec = prueba_frecuencias(nums)
    p_corr, z_corr = prueba_corridas(nums)
    p_poq,  c_poq  = prueba_poquer(nums)
    with open("parametros_aprobados.txt", "w", encoding="utf-8") as f:
        f.write("--- REPORTE DE PRUEBAS ESTADÍSTICAS ---\n")
        f.write("PARÁMETROS QUE PASAN TODAS LAS PRUEBAS:\n")
        f.write(f"Semilla (X0): {semilla}\n")
        f.write(f"Constante (a): {a}\n")
        f.write(f"Constante (c): {c}\n")
        f.write(f"Módulo (M): {M}\n\n")
        f.write("--- RESULTADOS ---\n")
        f.write(f"Promedios  : {'PASA' if p_prom else 'FALLA'} (Z = {z_prom:.4f})\n")
        f.write(f"Frecuencias: {'PASA' if p_frec else 'FALLA'} (Chi2 = {c_frec:.4f})\n")
        f.write(f"Corridas   : {'PASA' if p_corr else 'FALLA'} (Z = {z_corr:.4f})\n")
        f.write(f"Póquer     : {'PASA' if p_poq else 'FALLA'} (Chi2 = {c_poq:.4f})\n")
    print("Pruebas completadas y guardadas.")
if __name__ == "__main__":
    main()
