OBJETIVO:

El sistema permite gestionar un almacén de artículos mediante varias funcionalidades clave. En primer lugar, se pueden agregar nuevos artículos con su respectiva cantidad disponible. También es posible registrar solicitudes realizadas por usuarios, las cuales se almacenan y procesan en orden de llegada. El sistema permite procesar dichas solicitudes, reduciendo el stock del artículo correspondiente si existe disponibilidad. Además, se incluye una funcionalidad para visualizar el estado actual del almacén, mostrando todos los artículos y sus cantidades. Finalmente, se implementa un mecanismo para deshacer acciones recientes, lo que permite revertir operaciones registradas previamente en el sistema.

DESARROLLO: 

En el desarrollo del sistema se utilizaron tres estructuras de datos fundamentales.
-  En primer lugar, se implementó una lista enlazada para gestionar los artículos del almacén, ya que permite una inserción dinámica de elementos sin necesidad de redimensionar estructuras, siendo ideal para manejar un inventario que puede crecer o modificarse constantemente. 

- En segundo lugar, se utilizó una cola (FIFO) para administrar las solicitudes de los usuarios, garantizando que estas se procesen en el mismo orden en que fueron registradas, lo cual es fundamental para mantener la equidad en la atención.

 
- Finalmente, se empleó una pila (LIFO) para almacenar el historial de acciones, permitiendo deshacer la última operación realizada de manera eficiente. Estas estructuras fueron seleccionadas porque se adaptan de forma óptima a las necesidades del sistema, mejorando la organización, el rendimiento y la claridad en el manejo de los datos.

