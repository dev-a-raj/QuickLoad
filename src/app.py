import flet as ft
import yt_dlp
import os
import asyncio
import tempfile
from ctrls import*
#Basic Functions
def show_snackbar(page,message):
    page.show_dialog(ft.SnackBar(ft.Text(message)))
async def share_url(url):
    await ft.Share().share_uri(url)
async def open_url(url):
    await ft.UrlLauncher().launch_url(url)
async def copy(page, text):
    await ft.Clipboard().set(text)
    show_snackbar(page, "Copied")
async def paste(page, inp):
    text= await ft.Clipboard().get()
    if text:
        inp.value=str(text)
        show_snackbar(page, "Context pasted from clipboard.")
    else:
        show_snackbar(page, "Nothing to paste")

def hide(element):
    element.visible=False
def show(element):
    element.visible=True

def change_page(page, p1, p2):
    if page.navigation_bar.selected_index==0:
        p2.visible=False
        p1.visible=True
    else:
        p2.visible=True
        p1.visible=False


def download_sync(url, output_path):
    ydl_opts = {
        "format": "bestaudio[ext=m4a]/bestaudio",
        "outtmpl": output_path,
        "quiet": False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return ydl.prepare_filename(info)

async def download(page, url, status, file_picker):
    status.value="Downloading..."
    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            filepath = await asyncio.to_thread(
                download_sync, url, os.path.join(temp_dir, "%(title)s.%(ext)s")
            )

            with open(filepath, "rb") as f:
                audio_data = f.read()

            await file_picker.save_file(
                file_name=os.path.basename(filepath),
                src_bytes=audio_data
            )

        status.value = "Saved successfully!"

    except Exception as e:
        status.value = f"Download failed: {e}"

    page.update()

def search_youtube(query):
    ydl_opts = {
        "quiet": True,
        "extract_flat": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        results = ydl.extract_info(
            f"ytsearch10:{query}",
            download=False
        )

    videos = []

    for video in results.get("entries", []):
        videos.append({
            "title": video.get("title"),
            "url": video.get("url"),
            "duration": video.get("duration")
        })

    return videos

def search(e, page, status, search_stat_cont: ft.Column):
    try:
        search_stat_cont.controls=[]
        search_stat_cont.controls.append(
            search_loader:=ft.ProgressRing()
        )
        results = search_youtube(e.control.value)
        search_stat_cont.controls=[]
        for video in results:
            search_stat_cont.controls.append(
                SearchCard(title=video["title"], url=video["url"], dur= video["duration"], width=page.width)
            )
    except Exception as e:
        search_stat_cont.controls.append(
            ft.Column(
                controls=[
                    search_status:=ft.Text("Search to see results."),
                ], alignment=ft.MainAxisAlignment.CENTER,
                expand=True,
            )
        )