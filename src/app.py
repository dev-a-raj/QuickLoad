from curses import flash
import flet as ft
import yt_dlp
import os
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

def search(text, status, ring):
    status.visible=False
    ring.visible=True

async def get_downloads(page):
    storage = ft.StoragePaths()
    return await storage.get_application_support_directory()


def download_sync(url, output_path):
    ydl_opts = {
        'format': 'bestaudio[ext=m4a]/bestaudio',
        'outtmpl': output_path,
        'quiet': False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


async def download(page, url, status):
    try:
        if not url or not url.strip():
            status.value = "Please enter a URL!"
            page.update()
            return

        status.value = "Preparing download..."
        page.update()

        downloads = await get_downloads(page)

        output_path = os.path.join(
            downloads,
            "%(title)s.%(ext)s"
        )

        status.value = f"Downloading to: {downloads}"
        page.update()

        await asyncio.to_thread(
            download_sync,
            url,
            output_path
        )

        status.value = f"Downloaded successfully!\nLocation: {downloads}"

    except Exception as e:
        status.value = f"Download failed: {e}"

    page.update()