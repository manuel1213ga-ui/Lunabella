import sqlite3

def alimentar_tienda():
    conn = sqlite3.connect("maquillaje.db")
    cursor = conn.cursor()

    # Creamos la tabla oficial de cosméticos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        marca TEXT,
        categoria TEXT NOT NULL,
        imagen TEXT,
        stock INTEGER DEFAULT 20
    )
    """)

    # Datos estructurados del script original del Bloc de notas
    productos_crudos = {
        "Labios": ["Labial Mate Celestial","Brillo Aqua Glow","Labial Líquido Brisa","Delineador Coral Suave","Bálsamo Hidratante Luna","Labial Satinado Rosa","Gloss Cristal Azul","Tinta Labial Sunset","Labial Nude Bella","Brillo Volumen Plus","Labial Mate Velvet","Lápiz Labial Berry","Gloss Holográfico","Labial Cremoso Petal","Tinta Larga Duración","Labial Mate Rubí","Brillo Champagne","Delineador Precision","Labial Glow Pink","Bálsamo Tinted Coral"],
        "Ojos": ["Paleta Cielo Azul","Máscara Volumen XL","Delineador Líquido Negro","Sombra Glitter Estrella","Lápiz Khôl Profundo","Paleta Nude Suave","Máscara Curva Perfecta","Delineador Gel Azul","Sombra Mate Tierra","Iluminador de Ojos","Paleta Atardecer","Máscara Waterproof","Delineador Blanco Brillo","Sombra Metálica Plata","Lápiz de Cejas Castaño","Gel Fijador Cejas","Paleta Smokey","Máscara Fibras","Pestañas Postizas Drama","Primer de Ojos"],
        "Rostro": ["Base Líquida Luminosa","BB Cream Hidratante","Polvo Compacto Mate","Rubor Melocotón","Iluminador Champagne","Corrector Cobertura Total","Bronceador Sol Dorado","Primer Difuminador","Base Mate 24h","Contorno Esculpido","Rubor Coral Suave","Iluminador Líquido","Polvos Sueltos Traslúcidos","Corrector Ojeras","Spray Fijador","Base CC Cream","Rubor Crema Rosado","Iluminador Stick","Bronceador Mate","Primer Anti-poros"],
        "Uñas": ["Esmalte Azul Cielo","Esmalte Nude Perla","Top Coat Brillo","Esmalte Rojo Pasión","Esmalte Rosa Suave","Base Fortalecedora","Esmalte Glitter Plata","Esmalte Mate Negro","Quitaesmalte Suave","Lima Profesional","Esmalte Coral Vivo","Esmalte Lila Pastel","Aceite de Cutícula","Esmalte Holográfico","Kit Manicura Pro","Esmalte Verde Menta","Stickers Decorativos","Esmalte Dorado","Secador Rápido","Esmalte Burdeos"]
    }

    # URLs de imágenes genéricas y elegantes de Unsplash para Maquillaje
    imagenes_por_categoria = {
        "Labios": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=400",
        "Ojos": "https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=400",
        "Rostro": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400",
        "Uñas": "https://images.unsplash.com/photo-1604654894610-df490651e56c?w=400"
    }

    print("Inyectando catálogo de cosméticos...")
    for categoria, nombres in productos_crudos.items():
        img = imagenes_por_categoria[categoria]
        for i, nombre in enumerate(nombres):
            # Calculamos el precio exacto usando la fórmula que tenía tu archivo
            precio = float(150 + ((i * 37) % 35) * 10)
            
            # Verificamos si ya existe para evitar duplicados
            cursor.execute("SELECT id FROM productos WHERE nombre = ?", (nombre,))
            if not cursor.fetchone():
                cursor.execute("""
                    INSERT INTO productos (nombre, precio, marca, categoria, imagen, stock)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (nombre, precio, "Luna Bella", categoria, img, 20))
                
    conn.commit()
    conn.close()
    print("¡Base de datos 'maquillaje.db' lista con 80 productos, bro! 💄✨")

if __name__ == "__main__":
    alimentar_tienda()