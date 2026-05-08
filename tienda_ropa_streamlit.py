import streamlit as st
import pandas as pd

# --------------------------------------------------
# CONFIGURACIÓN GENERAL
# --------------------------------------------------
st.set_page_config(
    page_title="Urban Style Chile",
    page_icon="👕",
    layout="wide"
)

# --------------------------------------------------
# ESTILOS VISUALES
# --------------------------------------------------
st.markdown("""
<style>
    .main {
        background-color: #f7f7f7;
    }
    .titulo {
        text-align: center;
        font-size: 45px;
        font-weight: bold;
        color: #111111;
        margin-bottom: 5px;
    }
    .subtitulo {
        text-align: center;
        font-size: 20px;
        color: #555555;
        margin-bottom: 30px;
    }
    .card {
        background-color: white;
        padding: 18px;
        border-radius: 18px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.12);
        text-align: center;
        margin-bottom: 25px;
    }
    .precio {
        font-size: 22px;
        font-weight: bold;
        color: #d90429;
    }
    .footer {
        text-align: center;
        padding: 25px;
        color: #555555;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# PRODUCTOS DE EJEMPLO
# Puedes cambiar las imágenes por links propios o archivos locales
# --------------------------------------------------
productos = [
    {
        "nombre": "Polerón Oversize Negro",
        "precio": 24990,
        "categoria": "Polerones",
        "tallas": "S, M, L, XL",
        "imagen": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?auto=format&fit=crop&w=800&q=80"
    },
    {
        "nombre": "Polera Básica Blanca",
        "precio": 12990,
        "categoria": "Poleras",
        "tallas": "S, M, L",
        "imagen": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=800&q=80"
    },
    {
        "nombre": "Jeans Cargo Urbano",
        "precio": 29990,
        "categoria": "Pantalones",
        "tallas": "38, 40, 42, 44",
        "imagen": "https://images.unsplash.com/photo-1542272604-787c3835535d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "nombre": "Chaqueta Denim",
        "precio": 34990,
        "categoria": "Chaquetas",
        "tallas": "S, M, L",
        "imagen": "https://images.unsplash.com/photo-1543076447-215ad9ba6923?auto=format&fit=crop&w=800&q=80"
    },
    {
        "nombre": "Polera Oversize Negra",
        "precio": 14990,
        "categoria": "Poleras",
        "tallas": "S, M, L, XL",
        "imagen": "https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?auto=format&fit=crop&w=800&q=80"
    },
    {
        "nombre": "Jogger Streetwear",
        "precio": 22990,
        "categoria": "Pantalones",
        "tallas": "S, M, L",
        "imagen": "https://images.unsplash.com/photo-1506629905607-d9b1b2e3d746?auto=format&fit=crop&w=800&q=80"
    }
]

df = pd.DataFrame(productos)

# --------------------------------------------------
# ESTADO DEL CARRITO
# --------------------------------------------------
if "carrito" not in st.session_state:
    st.session_state.carrito = []

# --------------------------------------------------
# ENCABEZADO
# --------------------------------------------------
st.markdown('<div class="titulo">Urban Style Chile</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitulo">Ropa urbana, cómoda y con estilo para todos los días</div>', unsafe_allow_html=True)

# Banner principal
st.image(
    "https://images.unsplash.com/photo-1445205170230-053b83016050?auto=format&fit=crop&w=1600&q=80",
    use_container_width=True
)

st.write("")

# --------------------------------------------------
# FILTROS
# --------------------------------------------------
st.sidebar.header("Filtros")
categorias = ["Todos"] + sorted(df["categoria"].unique().tolist())
categoria_seleccionada = st.sidebar.selectbox("Categoría", categorias)

precio_maximo = st.sidebar.slider(
    "Precio máximo",
    min_value=int(df["precio"].min()),
    max_value=int(df["precio"].max()),
    value=int(df["precio"].max()),
    step=1000
)

if categoria_seleccionada != "Todos":
    df_filtrado = df[(df["categoria"] == categoria_seleccionada) & (df["precio"] <= precio_maximo)]
else:
    df_filtrado = df[df["precio"] <= precio_maximo]

# --------------------------------------------------
# CATÁLOGO
# --------------------------------------------------
st.subheader("Catálogo de productos")

columnas = st.columns(3)

for index, producto in df_filtrado.iterrows():
    with columnas[index % 3]:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image(producto["imagen"], use_container_width=True)
        st.markdown(f"### {producto['nombre']}")
        st.write(f"**Categoría:** {producto['categoria']}")
        st.write(f"**Tallas disponibles:** {producto['tallas']}")
        st.markdown(f'<div class="precio">${producto["precio"]:,} CLP</div>'.replace(",", "."), unsafe_allow_html=True)

        cantidad = st.number_input(
            f"Cantidad - {producto['nombre']}",
            min_value=1,
            max_value=10,
            value=1,
            key=f"cantidad_{index}"
        )

        talla = st.selectbox(
            f"Talla - {producto['nombre']}",
            producto["tallas"].split(", "),
            key=f"talla_{index}"
        )

        if st.button(f"Agregar al carrito", key=f"btn_{index}"):
            st.session_state.carrito.append({
                "Producto": producto["nombre"],
                "Talla": talla,
                "Cantidad": cantidad,
                "Precio unitario": producto["precio"],
                "Total": producto["precio"] * cantidad
            })
            st.success("Producto agregado al carrito")

        st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------
# CARRITO
# --------------------------------------------------
st.divider()
st.subheader("🛒 Carrito de compra")

if len(st.session_state.carrito) == 0:
    st.info("Aún no has agregado productos al carrito.")
else:
    carrito_df = pd.DataFrame(st.session_state.carrito)
    st.dataframe(carrito_df, use_container_width=True)

    total = carrito_df["Total"].sum()
    st.markdown(f"## Total a pagar: ${total:,.0f} CLP".replace(",", "."))

    if st.button("Vaciar carrito"):
        st.session_state.carrito = []
        st.rerun()

    mensaje = "Hola, quiero comprar:%0A"
    for item in st.session_state.carrito:
        mensaje += f"- {item['Producto']} | Talla {item['Talla']} | Cantidad {item['Cantidad']} | Total ${item['Total']:,} CLP%0A".replace(",", ".")
    mensaje += f"%0ATotal: ${total:,.0f} CLP".replace(",", ".")

    numero_whatsapp = "56912345678"  # Cambia este número por el tuyo
    link_whatsapp = f"https://wa.me/{numero_whatsapp}?text={mensaje}"

    st.link_button("Finalizar compra por WhatsApp", link_whatsapp)

# --------------------------------------------------
# CONTACTO
# --------------------------------------------------
st.divider()
st.subheader("Contacto")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("📍 Santiago, Chile")

with col2:
    st.write("📱 WhatsApp: +56 9 1234 5678")

with col3:
    st.write("📸 Instagram: @urbanstylechile")

st.markdown('<div class="footer">Página creada con Python + Streamlit</div>', unsafe_allow_html=True)
