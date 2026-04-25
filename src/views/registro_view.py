import flet as ft
from src.models.clientes import Cliente
from src.data import database


def vista_registro(page: ft.Page, container: ft.Container):

    mensaje = ft.Text("", size=13)
    preview_foto = ft.Image(
        src="https://randomuser.me/api/portraits/lego/1.jpg",
        width=110, height=110, border_radius=55,
        fit=ft.BoxFit.COVER,
    )

    cedula_field    = ft.TextField(label="Cédula *",            width=300)
    nombre_field    = ft.TextField(label="Nombre completo *",   width=300)
    direccion_field = ft.TextField(label="Dirección *",         width=300)
    telefono_field  = ft.TextField(label="Teléfono *",          width=300)
    foto_field      = ft.TextField(
        label="URL de foto (opcional)",
        hint_text="https://...",
        width=300,
        on_change=lambda e: actualizar_preview(e),
    )

    def actualizar_preview(e):
        if foto_field.value.strip().startswith("http"):
            preview_foto.src = foto_field.value.strip()
            page.update()

    def registrar(e):
        cedula    = cedula_field.value.strip()
        nombre    = nombre_field.value.strip()
        direccion = direccion_field.value.strip()
        telefono  = telefono_field.value.strip()
        foto      = foto_field.value.strip() or "https://randomuser.me/api/portraits/lego/1.jpg"

        if not cedula or not nombre or not direccion or not telefono:
            mensaje.value = "⚠ Todos los campos obligatorios deben estar llenos"
            mensaje.color = "red"
            page.update(); return

        if any(c.get_cedula() == cedula for c in database.clientes):
            mensaje.value = f"⚠ Ya existe un cliente con cédula {cedula}"
            mensaje.color = "red"
            page.update(); return

        nuevo_id = len(database.clientes) + 1
        nuevo = Cliente(nuevo_id, nombre, cedula, direccion, telefono, foto)
        database.clientes.append(nuevo)

        mensaje.value = f"✅ Cliente '{nombre}' registrado correctamente con ID {nuevo_id}"
        mensaje.color = "green"

        # Limpiar campos
        cedula_field.value    = ""
        nombre_field.value    = ""
        direccion_field.value = ""
        telefono_field.value  = ""
        foto_field.value      = ""
        preview_foto.src      = "https://randomuser.me/api/portraits/lego/1.jpg"
        page.update()

    btn_registrar = ft.ElevatedButton(
        content=ft.Text("👤 Registrar Cliente", size=14),
        bgcolor="#2E7D32", color="white",
        on_click=registrar,
    )

    container.content = ft.Column(
        controls=[
            ft.Text("👤 Registrar Nuevo Cliente", size=18, weight=ft.FontWeight.BOLD),
            ft.Row([
                ft.Column([
                    cedula_field,
                    nombre_field,
                    direccion_field,
                    telefono_field,
                    foto_field,
                    btn_registrar,
                    mensaje,
                ], spacing=10),
                ft.Column([
                    ft.Text("Vista previa foto:", size=12, color="grey"),
                    preview_foto,
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ], spacing=30),
        ],
        spacing=16,
        scroll=ft.ScrollMode.AUTO,
    )
    container.padding = 20
