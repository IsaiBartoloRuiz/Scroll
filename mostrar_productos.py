import flet as ft
from app.services.transacciones_api_productos import list_products
from app.styles.estilos import Colors, Textos_estilos

def products_view(page: ft.Page) -> ft.Control:
    total_text = ft.Text("Total de productos: (cargando...)", style=Textos_estilos.H4)

    # Encabezados
    columnas = [
        ft.DataColumn(label=ft.Text("Nombre", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Cantidad", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Fecha Ingreso", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Stock Min", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Stock Max", style=Textos_estilos.H4)),
    ]

    # Inicializar tabla vacía
    data = []
    tabla = ft.DataTable(
        columns=columnas,
        rows=data,
        width=900,
        heading_row_height=60,
        heading_row_color=Colors.BG,
        data_row_max_height=60,
        data_row_min_height=48
    )

    def cargar_datos(e=None):
        try:
            result = list_products()
            if "items" in result:
                products = result["items"]
                total_items = result.get("total", len(products))
                total_text.value = f"Total de productos: {total_items}"
                data.clear()
                for product in products:
                    data.append(
                        ft.DataRow(
                            cells=[
                                ft.DataCell(ft.Text(product.get("name", ""))),
                                ft.DataCell(ft.Text(str(product.get("quantity", "")))),
                                ft.DataCell(ft.Text(str(product.get("ingreso_date", "")))),
                                ft.DataCell(ft.Text(str(product.get("min_stock", "")))),
                                ft.DataCell(ft.Text(str(product.get("max_stock", "")))),
                            ]
                        )
                    )
                tabla.rows = data
                page.update()
            else:
                total_text.value = "Error: No se pudieron cargar los datos"
                page.update()
        except Exception as e:
            total_text.value = f"Error al cargar datos: {str(e)}"
            page.update()

    btn_recargar = ft.ElevatedButton("Recargar datos", on_click=cargar_datos)
    cargar_datos()
    # Columna con scroll automático
    contenido = ft.Column(
        spacing=30,
        scroll=ft.ScrollMode.AUTO,
        controls=[btn_recargar, total_text, ft.Container(content=tabla)]
    )
    return contenido