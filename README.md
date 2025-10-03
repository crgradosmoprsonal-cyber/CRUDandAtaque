# Script de fuerza bruta (Bash)

## Descripción

Pequeño script Bash que genera combinaciones de caracteres (a partir de un alfabeto definido) y hace peticiones POST a una API intentando autenticar un usuario con distintas contraseñas hasta encontrar la respuesta esperada.

## Archivos

* `bruteforce.sh` — script principal (ejemplo mostrado).

## Variables importantes

* `USERNAME` — nombre de usuario objetivo.
* `ALFABETO` — caracteres usados para generar combinaciones.
* `MAX_LEN` — longitud máxima de contraseñas a probar.
* `API_URL` — URL del endpoint de autenticación.

## Uso

1. Edita las variables en la parte superior del script:

   ```bash
   USERNAME="Crisxd3"
   ALFABETO="abcdefghijklmnopqrstuvwxyz"
   MAX_LEN=4
   API_URL="http://127.0.0.1:8000/login"
   ```
2. Haz ejecutable el script:
   ```bash
   chmod +x bruteforce.sh
   ```
3. Ejecuta:
   ```bash
   ./bruteforce.sh
   ```

Mientras corre, imprimirá cada intento y la respuesta del servidor. Al encontrar la frase configurada (por defecto `"Has ingresado correctamente"`), guarda la contraseña y termina.

## Ejemplo de salida
#Ejemplo Crisxd3
<img width="978" height="116" alt="image" src="https://github.com/user-attachments/assets/95fe0402-b1d4-4baa-ac41-619948f9e452" />
