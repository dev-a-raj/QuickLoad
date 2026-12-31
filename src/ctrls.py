from app import*
import flet as ft
from dataclasses import field

@ft.control
class SearchCard(ft.Card):
    title: str= ""
    url: str= ""
    dur: int=0
    def init(self):
        self.content = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(self.title, size=20),
                    ft.Row(
                        controls=[
                            ft.Button("Copy URL", icon=ft.Icons.COPY, on_click= self.copy_url),
                            ft.Text(f"{self.dur} sec")
                        ]
                    )
                ]
            ), padding=20
        )
    async def copy_url(self):
        await ft.Clipboard().set(value=self.url)