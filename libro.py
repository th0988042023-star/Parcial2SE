import streamlit as st
import requests

st.title("📚 Mi Biblioteca Personal")
st.write("Busque información de libros")

# Buscar libro por título
titulo_libro = st.text_input("Escriba el título del libro")

# API de Google Books (no requiere API key para uso básico)
BASE_URL = "https://www.googleapis.com/books/v1/volumes"

info_libro = []

with st.sidebar:
    st.header("Búsqueda Avanzada")
    autor = st.text_input("Buscar por autor")
    isbn = st.text_input("Buscar por ISBN")
    st.button("Buscar en sidebar")

if st.button("Buscar libro") or titulo_libro:
    query = titulo_libro
    
    if query:
        # Parámetros de búsqueda
        params = {
            "q": query,
            "maxResults": 5,
            "printType": "books"
        }
        
        response = requests.get(BASE_URL, params=params)
        data = response.json()
        
        if response.status_code == 200 and data.get("items"):
            # Tomar el primer resultado
            primer_libro = data["items"][0]
            volume_info = primer_libro["volumeInfo"]
            
            info_libro = {
                "titulo": volume_info.get("title", "No disponible"),
                "autores": ", ".join(volume_info.get("authors", ["Desconocido"])),
                "fecha_publicacion": volume_info.get("publishedDate", "No disponible"),
                "editorial": volume_info.get("publisher", "No disponible"),
                "paginas": volume_info.get("pageCount", "No disponible"),
                "categorias": ", ".join(volume_info.get("categories", ["No categorizado"])),
                "descripcion": volume_info.get("description", "Sin descripción disponible"),
                "idioma": volume_info.get("language", "No disponible"),
                "preview": volume_info.get("previewLink", ""),
                "thumbnail": volume_info.get("imageLinks", {}).get("thumbnail", "")
            }
            
            # Mostrar información del libro
            col1, col2 = st.columns([1, 2])
            
            with col1:
                if info_libro["thumbnail"]:
                    st.image(info_libro["thumbnail"], width=150)
            
            with col2:
                st.success(f"**Título:** {info_libro['titulo']}")
                st.success(f"**Autor(es):** {info_libro['autores']}")
                st.success(f"**Fecha de publicación:** {info_libro['fecha_publicacion']}")
                st.success(f"**Editorial:** {info_libro['editorial']}")
                st.success(f"**Páginas:** {info_libro['paginas']}")
                st.success(f"**Categorías:** {info_libro['categorias']}")
                st.success(f"**Idioma:** {info_libro['idioma']}")
                
                if info_libro["preview"]:
                    st.markdown(f"[🔗 Vista previa en Google Books]({info_libro['preview']})")
            
            # Descripción expandible
            with st.expander("Ver descripción completa"):
                st.write(info_libro["descripcion"])
                
        else:
            st.error("No se encontraron libros con ese título")
    else:
        st.warning("Por favor, ingrese un título de libro")

# Sección adicional: Mis libros leídos
st.markdown("---")
st.header("📖 Mis Libros Leídos")

# Ejemplo de datos estáticos (podrías conectarlo a una base de datos)
libros_ejemplo = [
    {"titulo": "El principito", "autor": "Antoine de Saint-Exupéry", "rating": 5}
]

for libro in libros_ejemplo:
    with st.container():
        col1, col2, col3 = st.columns([3, 2, 1])
        with col1:
            st.write(f"**{libro['titulo']}**")
        with col2:
            st.write(libro['autor'])
        with col3:
            st.write("⭐" * libro['rating'])
        st.markdown("---")