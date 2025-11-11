# Microservicio de Factorial

## Descripción
Microservicio Flask que recibe un número por URL y devuelve su factorial junto con información adicional en formato JSON.

**Ejemplo:**
```
http://localhost:5000/factorial/5
```

## Pregunta de Análisis: Comunicación con Servicio de Historial

### ¿Cómo modificaría el diseño si tuviera que comunicarse con otro servicio que almacena el historial de cálculos en una base de datos externa?

Para integrar la comunicación con un servicio externo de historial, haría las siguientes modificaciones:

1. **Agregar una biblioteca para peticiones HTTP**: Instalar `requests` para comunicarse con el otro microservicio.

2. **Crear una función para enviar datos al servicio de historial**: Después de calcular el factorial, haría una petición POST al servicio externo enviando los datos del cálculo (número, factorial, fecha/hora).

3. **Modificar la ruta principal**: En la función `calcular_factorial`, después de calcular el resultado pero antes de devolver la respuesta, llamaría a la función que envía los datos al servicio de historial.

4. **Manejar errores de comunicación**: Usar un bloque try-except para que si el servicio de historial no está disponible, el microservicio aún pueda devolver el resultado del cálculo sin fallar completamente. Esto hace que el servicio sea más robusto.

5. **Configuración externa**: Guardar la URL del servicio de historial en una variable de configuración o variable de entorno, para poder cambiarla fácilmente sin modificar el código.

### Ejemplo conceptual del código modificado:

```python
import requests

HISTORIAL_SERVICE_URL = "http://localhost:5001/historial"

def enviar_a_historial(numero, factorial, etiqueta):
    try:
        requests.post(HISTORIAL_SERVICE_URL, json={
            "numero": numero,
            "factorial": factorial,
            "etiqueta": etiqueta
        }, timeout=2)
    except:
        print("No se pudo guardar en historial")

# En la ruta, después de calcular:
enviar_a_historial(numero, factorial, etiqueta)
```

Esta arquitectura permite que ambos servicios funcionen de manera independiente (desacoplamiento), lo cual es una buena práctica en microservicios.
