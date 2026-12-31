# dog_ar — instrucciones permanentes
Proyecto de ropa y accesorios para perros. Repositorio público DannyPrototype/dog_ar y Drive dog_ar; mantener proyectos anteriores intactos. GitHub Pages solo después de aprobación explícita. Nunca incluir credenciales, datos de clientes ni imágenes de cámara privadas en archivos públicos.
## Fases por producto
1. Fotografías: geometría, medidas, material, detalles, evidencia e incertidumbres; solicitar aprobación.
2. Reconstrucción 3D volumétrica real y editable (Blender), identificar aproximaciones de caras ocultas; solicitar aprobación.
3. UV/PBR, render fotorrealista, GLB optimizado; solicitar aprobación.
4. Visor Three.js 360°, zoom, pantalla completa, tacto y versión offline con dependencias empacadas. WebXR espacial con alternativa 3D; Try-On canino cuando corresponda. Solicitar aprobación.
5. Validación con pruebas reales y correcciones; publicar solo tras autorización.
## Perfil canino
Seleccionar raza o mestizo/desconocido, estructura corporal independiente de raza, y medidas de cuello, pecho, lomo y cabeza según prenda. Mostrar catálogo por ropa y accesorios. Una raza no garantiza talla. Compatibilidad determinada por tabla real del fabricante y medidas; sin evidencia mostrar no evaluado. Registrar soporte de anclajes por producto (cabeza, cuello, torso, lomo, patas), oclusión y escala.
MediaPipe estándar humano no es detector canino: evaluar detector de pose animal con puntos caninos y licencia compatible. Procesar cámara localmente cuando posible; no inferir medidas exactas de fotografía sin calibración. Validar seguimiento en posturas, ángulos, pelaje y tamaños diversos. No afirmar AR/try-on hasta comprobarlo.
## Persistencia
Mantener PROGRESO.md, manifest.json, CONTROL_CALIDAD.csv. Originales, maestro, texturas, GLB, renders, visor y pruebas por producto. Registrar hash, versiones, calidad, pendientes, y evidencia. Reutilizar scripts/caché. Android Samsung S24 Plus y Ubuntu como objetivos principales. No inventar resultados ni productos.
