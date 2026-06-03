from flask import Flask

app = Flask(__name__)

# --- DISEÑO VISUAL DE LA PÁGINA (CSS) ---
ESTILOS = """
<style>
    body { font-family: Arial, sans-serif; margin: 0; background: #f5f5f5; }
    header { background: #1a6b3a; color: white; padding: 20px; text-align: center; }
    nav { background: #145230; padding: 10px; text-align: center; }
    nav a { color: white; text-decoration: none; margin: 0 20px; font-size: 16px; font-weight: bold; }
    nav a:hover { text-decoration: underline; }
    
    .contenedor-principal { display: flex; flex-wrap: wrap; max-width: 1200px; margin: 20px auto; padding: 0 20px; gap: 20px; }
    .seccion-izquierda { flex: 2; min-width: 300px; }
    .seccion-derecha { flex: 1; min-width: 280px; }
    
    .contenido { background: white; padding: 30px; margin-bottom: 20px; border-radius: 8px; box-shadow: 0px 2px 5px rgba(0,0,0,0.05); }
    h2 { color: #1a6b3a; margin-top: 0; margin-bottom: 15px; border-bottom: 2px solid #eee; padding-bottom: 5px; }
    p, li, td { color: #555; line-height: 1.6; font-size: 15px; }
    
    .grid-productos { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 20px; margin-top: 20px; }
    .tarjeta-producto { background: white; border: 1px solid #ddd; border-radius: 8px; padding: 15px; text-align: center; box-shadow: 0 2px 4px rgba(0,0,0,0.02); }
    .tarjeta-producto img { width: 100%; height: 140px; object-fit: cover; border-radius: 6px; margin-bottom: 10px; background: #eee; }
    .tarjeta-producto h3 { margin: 10px 0 5px 0; font-size: 16px; color: #333; }
    .tarjeta-producto .precio { color: #1a6b3a; font-weight: bold; font-size: 18px; margin-bottom: 12px; }
    
    .btn { background: #1a6b3a; color: white; border: none; padding: 8px 15px; border-radius: 4px; cursor: pointer; font-weight: bold; width: 100%; transition: background 0.2s; }
    .btn:hover { background: #145230; }
    .btn-vaciar { background: #d9534f; margin-top: 15px; }
    .btn-vaciar:hover { background: #c9302c; }
    
    table { border-collapse: collapse; width: 100%; }
    td { padding: 10px 5px; border-bottom: 1px solid #eee; }
    td:first-child { font-weight: bold; color: #333; }
    
    .lista-carrito { list-style: none; padding: 0; margin: 0; }
    .lista-carrito li { padding: 10px 0; border-bottom: 1px solid #eee; display: flex; justify-content: space-between; font-size: 14px; }
    .total-carrito { font-size: 18px; font-weight: bold; color: #333; text-align: right; margin-top: 15px; }
    
    footer { text-align: center; padding: 15px; background: #eee; font-size: 13px; color: #777; margin-top: 40px; }
</style>
"""

# --- CÓDIGO INTERACTIVO DEL CARRITO (JAVASCRIPT) ---
SCRIPT_CARRITO = """
<script>
    let carrito = [];
    let total = 0;

    function agregarAlCarrito(nombre, precio) {
        carrito.push({ nombre: nombre, precio: precio });
        total += precio;
        actualizarInterfaz();
    }

    function vaciarCarrito() {
        carrito = [];
        total = 0;
        actualizarInterfaz();
    }

    function actualizarInterfaz() {
        const listaHtml = document.getElementById('elementos-carrito');
        const totalHtml = document.getElementById('total-precio');
        listaHtml.innerHTML = '';
        
        if (carrito.length === 0) {
            listaHtml.innerHTML = '<li>El carrito está vacío.</li>';
        } else {
            carrito.forEach(item => {
                const li = document.createElement('li');
                li.innerHTML = `<span>${item.nombre}</span> <span>S/ ${item.precio.toFixed(2)}</span>`;
                listaHtml.appendChild(li);
            });
        }
        totalHtml.innerText = total.toFixed(2);
    }
</script>
"""

# --- BARRA DE NAVEGACIÓN REUTILIZABLE ---
NAV = """
<header><h1>Minimarket Margot</h1></header>
<nav>
    <a href="/">Inicio</a>
    <a href="/productos">Productos</a>
    <a href="/contacto">Contacto</a>
</nav>
"""

# --- RUTA PRINCIPAL: INICIO ---
@app.route("/")
def inicio():
    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Minimarket Margot - Inicio</title>
    {ESTILOS}
</head>
<body>
    {NAV}
    <div class="contenedor-principal">
        <div class="seccion-izquierda">
            <div class="contenido">
                <h2>Bienvenido a Minimarket Margot</h2>
                <p>Somos una tienda familiar con más de 10 años sirviendo a nuestra comunidad.</p>
                <p>Encontrarás abarrotes, bebidas, snacks, lácteos y productos de limpieza a precios justos.</p>
            </div>
            <div class="contenido">
                <h2>Horario de Atención</h2>
                <table>
                    <tr><td>Lunes a Viernes</td><td>8:00 am - 9:00 pm</td></tr>
                    <tr><td>Sábados y Domingos</td><td>8:00 am - 10:00 pm</td></tr>
                </table>
            </div>
        </div>
        <div class="seccion-derecha">
            <div class="contenido">
                <h2>Información</h2>
                <table>
                    <tr><td>Teléfono</td><td>123 456 789</td></tr>
                    <tr><td>Correo</td><td>margot@gmail.com</td></tr>
                </table>
            </div>
        </div>
    </div>
    <footer>© 2026 Minimarket Margot</footer>
</body>
</html>
"""

# --- RUTA: PRODUCTOS Y CARRITO ---
@app.route("/productos")
def productos():
    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Minimarket Margot - Productos</title>
    {ESTILOS}
</head>
<body>
    {NAV}
    <div class="contenedor-principal">
        <div class="seccion-izquierda">
            <div class="contenido">
                <h2>Nuestros Productos</h2>
                <div class="grid-productos">
                    <div class="tarjeta-producto">
                        <img src="/static/arroz.jpg" alt="Arroz">
                        <h3>Arroz Extra (1kg)</h3>
                        <div class="precio">S/ 4.50</div>
                        <button class="btn" onclick="agregarAlCarrito('Arroz Extra 1kg', 4.50)">Agregar</button>
                    </div>
                    <div class="tarjeta-producto">
                        <img src="/static/leche.jpg" alt="Leche">
                        <h3>Leche Evaporada</h3>
                        <div class="precio">S/ 4.20</div>
                        <button class="btn" onclick="agregarAlCarrito('Leche Evaporada', 4.20)">Agregar</button>
                    </div>
                    <div class="tarjeta-producto">
                        <img src="/static/gaseosa.jpg" alt="Gaseosa">
                        <h3>Gaseosa 1.5L</h3>
                        <div class="precio">S/ 6.00</div>
                        <button class="btn" onclick="agregarAlCarrito('Gaseosa 1.5L', 6.00)">Agregar</button>
                    </div>
                    <div class="tarjeta-producto">
                        <img src="/static/aceite.jpg" alt="Aceite">
                        <h3>Aceite de Cocina (1L)</h3>
                        <div class="precio">S/ 8.50</div>
                        <button class="btn" onclick="agregarAlCarrito('Aceite de Cocina 1L', 8.50)">Agregar</button>
                    </div>
                </div>
            </div>
        </div>
        <div class="seccion-derecha">
            <div class="contenido">
                <h2>🛒 Carrito de Compras</h2>
                <ul id="elementos-carrito" class="lista-carrito">
                    <li>El carrito está vacío.</li>
                </ul>
                <div class="total-carrito">Total: S/ <span id="total-precio">0.00</span></div>
                <button class="btn btn-vaciar" onclick="vaciarCarrito()">Vaciar Carrito</button>
            </div>
        </div>
    </div>
    <footer>© 2026 Minimarket Margot</footer>
    {SCRIPT_CARRITO}
</body>
</html>
"""

# --- RUTA: CONTACTO ---
@app.route("/contacto")
def contacto():
    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Minimarket Margot - Contacto</title>
    {ESTILOS}
</head>
<body>
    {NAV}
    <div class="contenido" style="max-width: 600px; margin: 40px auto;">
        <h2>Contacto</h2>
        <p>¿Quieres hacer un pedido grande? ¡Escríbenos!</p>
        <table>
            <tr><td>Teléfono:</td><td>123 456 789</td></tr>
            <tr><td>Correo:</td><td>margot@gmail.com</td></tr>
        </table>
    </div>
    <footer>© 2026 Minimarket Margot</footer>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
