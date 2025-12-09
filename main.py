import flet as ft

def main(page: ft.Page):
    page.title = "Carta Restaurante"
    page.add(ft.Text("Bienvenido a la carta del restaurante"))

ft.app(target=main)
