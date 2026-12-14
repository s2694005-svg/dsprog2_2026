import flet as ft
import requests

def main(page: ft.Page):
    page.title = "My Weater"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#FFF5FA"
    page.padding = 25

    title = ft.Text(
        "♡ My Weather ♡",
        size=32,
        weight=ft.FontWeight.BOLD,
        color="#B58ABF"
    )

    subtitle = ft.Text(
        "今日のお天気をチェックしよう ☁️",
        size=14,
        color="#C5A6CE"
    )

    url = "https://www.jma.go.jp/bosai/common/const/area.json"
    data_json = requests.get(url).json()
    offices = data_json["offices"]

    area_options = []

    for code, area in offices.items():
        area_options.append(
            ft.dropdown.Option(
                key=code,
                text=area["name"]
            )
        )

    result_text = ft.Text(
        "好きな地域を選んでね",
        size=15,
        color="#A58AB0",
    )

    area_dropdown = ft.Dropdown(
        label="地域を選択",
        hint_text="地域を選んでね",
        options=area_options,
        width=300,
        border_color="#E8CDEB",
        focused_border_color="#C99BD5",
        border_radius=18,
        bgcolor="#FFF9FD",
        text_size=15,
        color="#92769C",
    )

    def area_changed(e):
        area_code = area_dropdown.value

        if not area_code:
            return

        weather_url = (
            "https://www.jma.go.jp/bosai/forecast/data/forecast/{area_code}.json"
        )

        try:
            response = requests.get(weather_url, timeout=10)
            response.raise_for_status()
            weather_json = response.json()

            area_name = offices[area_code]["name"]

            result_text.value = (
                "{area_name}の天気予報を取得しました"
            )

            print(weather_json)

        except requests.RequestException as error:
            result_text.value = "天気予報を取得できませんでした"
            print(error)

        page.updata()

    area_dropdown.on_change = area_changed

    select_card = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "SELECT AREA",
                    size=13,
                    color="#C394CE",
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "地域を選択してね",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color="#A77BAF",
                ),
                area_dropdown,
                result_text,
            ],
            spacing=18,
        ),
        bgcolor="#FFFFFF",
        padding=25,
        border_radius=25,
        width=370,
    )

    page.add(
        ft.Column(
            [
                title,
                subtitle,
                ft.Container(height=15),
                select_card,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        )
    )

ft.run(main)