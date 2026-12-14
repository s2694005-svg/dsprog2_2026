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

    result_text = ft.Text(
        "好きな地域を選んでね",
        size=15,
        color="#A58AB0",
    )

    forecast_column = ft.Column(
        spacing=12
    )

    def area_changed(e):
        print("地域選択の処理が動いたよ")
        print("選択された地域コード:", e.control.value)
        area_code = e.control.value

        if not area_code:
            return

        weather_url = (
            f"https://www.jma.go.jp/bosai/forecast/data/forecast/{area_code}.json"
        )

        try:
            response = requests.get(weather_url, timeout=10)
            response.raise_for_status()
            weather_json = response.json()

            area_name = offices[area_code]["name"]

            result_text.value = f"{area_name}の週間天気予報"

            weekly_data = weather_json[1]["timeSeries"][0]

            dates = weekly_data["timeDefines"]
            areas = weekly_data["areas"]

            forecast_column.controls.clear()

            for area in areas:
                region_name = area["area"]["name"]
                weathers = area["weatherCodes"]
                weather_texts = area.get("weathers", [])
                pops = area.get("pops", [])

                forecast_cards = []

                for i, date in enumerate(dates):
                    day = date[5:10].replace("-", "/")

                    if "T" in date:
                        from datetime import datetime
                        weekday = ["月", "火", "水", "木", "金", "土", "日"]
                        date_obj = datetime.fromisoformat(date)
                        day_name = weekday[date_obj.weekday()]
                    else:
                        day_name = ""

                    code = weathers[i]

                    if code.startswith("1"):
                        icon = "☀️"
                    elif code.startswith("2"):
                        icon = "☁️"
                    elif code.startswith("3"):
                        icon = "☔️"
                    elif code.startswith("4"):
                        icon = "⛄️"
                    else:
                        icon = "🌤️"

                    weather = (
                        weather_texts[i]
                        if i < len(weather_texts)
                        else "天気予報なし"
                    )

                    rain = (
                        pops[i] + "%"
                        if i < len(pops) and pops[i]
                        else "--"
                    )

                    forecast_cards.append(
                        ft.Container(
                            content=ft.Row(
                                [
                                    ft.Text(
                                        f"{day} ({day_name})",
                                        color="#A77BAF",
                                        size=14,
                                    ),
                                    ft.Text(icon, size=25),
                                    ft.Column(
                                        [
                                            ft.Text(
                                                weather,
                                                size=13,
                                                color="#92769C",
                                            ),
                                            ft.Text(
                                                f"降水確率 {rain}",
                                                size=11,
                                                color="#B49BBE",
                                            )
                                        ],
                                        spacing=3,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            bgcolor="#FFF5FA",
                            padding=12,
                            border_radius=15,
                        )
                    )

                forecast_column.controls.append(
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(
                                    f"{region_name}",
                                    size=18,
                                    weight=ft.FontWeight.BOLD,
                                    color="#A77BAF",
                                ),
                                *forecast_cards,
                            ],
                            spacing=10,
                        ),
                        bgcolor="#FFFFFF",
                        padding=18,
                        border_radius=20,
                    )
                ) 

            forecast_column.controls.extend(forecast_cards)

            page.update()

        except (requests.RequestException, ValueError, KeyError, IndexError) as error:
            result_text.value = "天気予報を取得できませんでした"
            print(error)
            page.update()


    def test_change(e):
        print("TEST_CHANGE", e.control.value)

    area_dropdown.on_select = area_changed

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

    page.scroll = ft.ScrollMode.AUTO

    page.add(
        ft.Column(
            [
                title,
                subtitle,
                ft.Container(height=15),
                select_card,
                forecast_column,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        )
    )

ft.run(main)