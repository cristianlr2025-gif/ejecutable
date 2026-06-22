# Fuentes recuperadas — Lógica de reportes

Se recuperó la lógica de reportes de **dos formas distintas**, con distinto nivel de fidelidad.

## 1) KenworthEste — fuente ÍNTEGRA (desde git)

25/25 reportes en `KenworthEste/Logica_Reportes/`. Recuperados del historial de git
(no descompilados). **Fidelidad 100%**, son el código original tal cual.

## 2) Rio_Bravo, KREI, Kenworth_Sonora — DESCOMPILADOS desde .pyc

Su código fuente nunca se subió al repo (solo existía como `.pyd` compilado), pero
sí quedó el **bytecode** en las carpetas `__pycache__`. Se descompiló con **pycdc
(Decompyle++)**, eligiendo para cada archivo la versión de bytecode (3.10/3.11/3.12)
que mejor se descompiló.

Resultado: **29 completos + 6 parciales** (34 reportes + `Rotacion`).

### ⚠️ Importante sobre los descompilados

- **No son idénticos al original**; son una reconstrucción. Revísalos antes de usar.
- **Artefacto de argumentos por nombre**: pycdc muestra los kwargs de forma rara.
  Por ejemplo:
  - `pd.read_excel(path, 'Hoja2', **('sheet_name',))`  →  significa  `pd.read_excel(path, sheet_name='Hoja2')`
  - `df.replace(';', '_', True, **('to_replace','value','regex'))`  →  `df.replace(to_replace=';', value='_', regex=True)`
  Hay que reescribir esos `**('nombre',)` como argumentos normales `nombre=valor`.
- **Control de flujo**: try/except/for/while a veces quedan enredados (continue
  duplicados, bloques anidados de más). La lógica está, pero hay que ordenarla.
- **Imports**: aparecen como `from globalModulesShare...` (sin el prefijo relativo
  `...`). Ajustar a `from ...globalModulesShare...` según corresponda.

### Archivos PARCIALES (pycdc no terminó el cuerpo)

Para estos 6 se incluye además un `.bytecode.txt` con el **desensamblado completo**
(siempre íntegro), para reconstruir manualmente lo que falta:

- Rio_Bravo/Logica_Reportes/Back_Order
- Rio_Bravo/Logica_Reportes/Contabilidad
- Rio_Bravo/Logica_Reportes/Refacciones
- Rio_Bravo/Logica_Reportes/VentasPerdidas
- KREI/Logica_Reportes/KREI_Compras
- Kenworth_Sonora/Logica_Reportes/Rotacion

## Notas

- Las cabeceras de los `.pyc` indican que el original se compiló ~mayo 2024 desde
  equipos de Kenworth (usuarios "Angel Rodriguez" / "Luis Angel Vallejo").
- Esta carpeta es de referencia/edición. El ejecutable corre con los `.pyd`.
