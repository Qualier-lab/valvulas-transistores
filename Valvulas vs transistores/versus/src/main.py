# ...existing code...
import flet as ft


def main(page: ft.Page):
    page.bgcolor = ft.Colors.BLUE_GREY_800
    page.title = "Válvulas vs Transistores — Arrastra al año correcto"
    page.padding = 20

    # items: key -> label
    items = [
        {"key": "valvula", "label": "Válvula (válvulas)"},
        {"key": "transistor", "label": "Transistor"},
    ]

    # lookup seguro para evitar StopIteration
    key_to_label = {it["key"]: it["label"] for it in items}

    years = ["1904", "1906", "1947"]  # objetivos de drop
    placed = {}  # year -> item_key

    def build_draggables():
        available = [it for it in items if it["key"] not in placed.values()]
        return ft.Row(
            [
                ft.Draggable(
                    content=ft.Container(
                        ft.Text(it["label"], size=16, color=ft.Colors.WHITE),
                        padding=10,
                        bgcolor=ft.Colors.BLUE_GREY_700,
                        border_radius=8,
                    ),
                    content_when_dragging=ft.Container(
                        ft.Text(it["label"], size=16, color=ft.Colors.WHITE70),
                        padding=10,
                        bgcolor=ft.Colors.BLUE_GREY_600,
                        border_radius=8,
                    ),
                    data=it["key"],
                    group="items",
                )
                for it in available
            ],
            spacing=20,
        )

    def make_target(year):
        # muestra el contenido según si ya hay algo colocado
        if year in placed:
            key = placed[year]
            # usar lookup seguro (evita StopIteration)
            label = key_to_label.get(key, f"({key})")
            # determinar si es correcto
            correct = (key == "transistor" and year == "1947") or (
                key == "valvula" and year in ("1904", "1906")
            )
            bgcolor = ft.Colors.GREEN_700 if correct else ft.Colors.RED_700
            return ft.DragTarget(
                content=ft.Container(
                    ft.ElevatedButton(
                        content=ft.Column(
                            [
                                ft.Text(year, size=14, color=ft.Colors.WHITE70),
                                ft.Text(label, size=16, color=ft.Colors.WHITE),
                            ],
                            tight=True,
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                        bgcolor=bgcolor,
                        on_click=lambda e: None,  # botón no interactivo
                    ),
                    width=160,
                    height=80,
                    border_radius=8,
                ),
                group="items",
                on_accept=lambda e, y=year: on_accept(e, y),
            )
        else:
            return ft.DragTarget(
                content=ft.Container(
                    ft.ElevatedButton(
                        content=ft.Column(
                            [
                                ft.Text(year, size=14, color=ft.Colors.WHITE70),
                                ft.Text("Arrastra aquí", size=14, color=ft.Colors.WHITE70),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                        bgcolor=ft.Colors.BLUE_GREY_600,
                        on_click=lambda e: None,
                    ),
                    width=160,
                    height=80,
                    border_radius=8,
                ),
                group="items",
                on_will_accept=lambda e: True,
                on_accept=lambda e, y=year: on_accept(e, y),
            )

    def on_accept(e, year):
        # validar dato recibido
        if not e.data or e.data not in key_to_label:
            return
        # si el mismo item ya estaba en otro año, quitarlo
        for y, k in list(placed.items()):
            if k == e.data and y != year:
                del placed[y]
        placed[year] = e.data
        refresh()

    def reset_clicked(e):
        placed.clear()
        refresh()

    def refresh():
        # reconstruir la UI
        page.controls.clear()
        page.add(
            ft.Column(
                [
                    ft.Text("Arrastra cada elemento al año en que fue creado", size=18, color=ft.Colors.WHITE),
                    ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text("Elementos", size=16, color=ft.Colors.WHITE70),
                                    build_draggables(),
                                ],
                                spacing=10,
                            ),
                            ft.Column(
                                [
                                    ft.Text("Años", size=16, color=ft.Colors.WHITE70),
                                    ft.Row([make_target(y) for y in years], spacing=16),
                                ],
                                spacing=10,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Row(
                        [
                            ft.ElevatedButton("Reiniciar", on_click=reset_clicked, bgcolor=ft.Colors.BLUE_GREY_700),
                        ],
                        spacing=20,
                    ),
                    ft.Text(
                        "Notas: Válvulas: 1904/1906 (ej. diodo 1904, tríodo 1906). Transistor: 1947.",
                        color=ft.Colors.WHITE54,
                        size=12,
                    ),
                ],
                spacing=18,
            )
        )
        page.update()

    refresh()


ft.app(target=main)
# ...existing code...