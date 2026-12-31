import threading
import flet as ft
import yt_dlp
import asyncio
from app import*
from ctrls import*

def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE_500)
    page.title = "QuickLoad"
    page.padding=15
    page.appbar=ft.AppBar(
        leading=ft.Icon(ft.Icons.DOWNLOAD),
        title=ft.Text("QuickLoad", size=20, weight=ft.FontWeight.BOLD),
        title_spacing=0,
        elevation=2
    )
    """Appbar"""

    
    file_picker = ft.FilePicker()
    page.services.append(file_picker)
    storage=ft.SharedPreferences()

    search_page=ft.Container(
        content=ft.Column(
            controls=[
                search_inp:=ft.TextField(
                    hint_text="Search or enter URL for details", 
                    border_color=ft.Colors.BLUE_400, 
                    border_radius=15, 
                    keyboard_type=ft.KeyboardType.WEB_SEARCH,
                    on_submit=lambda e: threading.Thread(target=search, args=[e, page, search_status, search_stat_cont]).start()
                ),
                search_stat_cont:=ft.Column(
                    controls=[
                        search_status:=ft.Text("Search to see results."),
                        search_loader:=ft.ProgressRing(visible=False)
                    ],
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    scroll=ft.ScrollMode.AUTO
                ),
            ], expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ), expand=True
    )
    """Search Page"""

    async def download_async(e):
        download_status.value="Downloading..."
        await download(page, url_inp.value, download_status, file_picker)
    download_card=ft.Card(
        content=ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(controls=[ft.Icon(ft.Icons.AUDIOTRACK), ft.Text("Download Audio", size=25)]),
                    url_inp:=ft.TextField(label="URL of the video", border_color=ft.Colors.BLUE_400, border_radius=15, keyboard_type=ft.KeyboardType.URL),
                    ft.FilledButton("Download", icon=ft.Icons.DOWNLOAD, width=page.width, on_click=download_async),
                    download_status:=ft.Text("Copy link of any video on YouTube and paste it here.")
                ], spacing=5
            ), padding=20
        )
    )
    
    download_page= ft.Container(
        content=download_card,
        visible=False
    )
    page.navigation_bar=ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.SEARCH, label="Search"),
            ft.NavigationBarDestination(icon=ft.Icons.DOWNLOAD, label="Download"),
        ],
        label_behavior=ft.NavigationBarLabelBehavior.ONLY_SHOW_SELECTED,
        on_change=lambda e: change_page(page, search_page, download_page)
    )
    page.add(
        search_page,
        download_page
    )
ft.run(main, no_cdn=True)