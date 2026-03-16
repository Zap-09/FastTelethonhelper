import sys
from pathlib import Path
import time
from tqdm import tqdm

sys.path.insert(0, f"{Path(__file__).parent.resolve()}")
from FastTelethon import upload_file, download_file
from telethon import TelegramClient
from telethon.tl.custom import Message
from typing import Callable

__all__ = [
    "fast_download", "fast_upload"
]


class Timer:
    def __init__(self, time_between=5):
        self.start_time = time.time()
        self.time_between = time_between

    def can_send(self):
        if time.time() > (self.start_time + self.time_between):
            self.start_time = time.time()
            return True
        return False


def progress_bar_str(done, total):
    percent = round(done / total * 100, 2)
    strin = "░░░░░░░░░░"
    strin = list(strin)
    for i in range(round(percent) // 10):
        strin[i] = "█"
    strin = "".join(strin)
    final = f"Percent: {percent}%\n{human_readable_size(done)}/{human_readable_size(total)}\n{strin}"
    return final


def human_readable_size(size, decimal_places=2):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB', 'PB']:
        if size < 1024.0 or unit == 'PB':
            break
        size /= 1024.0
    return f"{size:.{decimal_places}f} {unit}"


async def fast_download(client: TelegramClient,
                        msg: Message,
                        reply: Message | None = None,
                        download_folder: str | Path | None = None,
                        filename: str | None = None,
                        progress_bar_function: Callable | None = None,
                        description: str | None = None,
                        show_progress: bool = False) -> str:
    """
    Download function of FastTelethonHelper
    :param client: TelegramClient object
    :param msg: The message obj you want to download files from
    :param reply: (Optional) Telegram message you want to use as progress bar in a channel/chat
    :param download_folder: (Optional) Download location of the file, defaults to '/downloads'
    :param filename: (Optional) The name you want to download the file as, defaults to attachment filename
    :param progress_bar_function: (Optional) If you want to use your own custom progress bar function
    :param description: (Optional) Description of the built-in progress bar
    :param show_progress: (Optional) Whether to show the built-in progress bar, defaults to False
    :return: Downloaded file location
    """
    if description is None:
        description = "Downloading..."

    if msg is None:
        raise TypeError("msg cannot be None")

    file = msg.document

    if file is None:
        raise ValueError(f"No file attached to this message. Message id: {msg.id}")

    if filename is None:
        filename = msg.file.name or str(msg.id)

    if download_folder is None:
        default_dir = Path("downloads")

        download_location = default_dir / filename
    else:
        download_location = Path(download_folder) / filename

    download_location.parent.mkdir(parents=True, exist_ok=True)

    with open(download_location, "wb") as f:
        if reply:
            timer = Timer()
            progress_bar_function = progress_bar_str

            async def progress_bar(downloaded_bytes, total_bytes):
                if timer.can_send():
                    data = progress_bar_function(downloaded_bytes, total_bytes)
                    await reply.edit(f"Downloading...\n{data}")

            await download_file(
                client=client,
                location=file,
                out=f,
                progress_callback=progress_bar
            )

        elif progress_bar_function is None and show_progress:
            pbar = tqdm(
                total=file.size,
                unit="B",
                unit_scale=True,
                dynamic_ncols=True,
                desc=description
            )

            async def terminal_progress(downloaded_bytes, _total_bytes):
                pbar.update(downloaded_bytes - pbar.n)

            await download_file(
                client=client,
                location=file,
                out=f,
                progress_callback=terminal_progress
            )

            pbar.close()


        elif progress_bar_function is not None:
            await download_file(
                client=client,
                location=file,
                out=f,
                progress_callback=progress_bar_function
            )
        else:
            await download_file(
                client=client,
                location=file,
                out=f
            )
    return str(download_location)


async def fast_upload(client: TelegramClient,
                      file_location: str | Path,
                      reply: Message | None = None,
                      name: str | None = None,
                      description: str | None = None,
                      progress_bar_function: Callable | None = None,
                      show_progress: bool = False):
    """
    Upload function of FastTelethonHelper
    :param client: TelegramClient object
    :param file_location: Location of the file to upload
    :param reply:(Optional) Telegram message you want to use as progress bar in a channel/chat
    :param name: (Optional) Change the filename of the uploaded file, defaults to the filename
    :param description: (OOptional) Description of the built-in progress bar, defaults to filename
    :param progress_bar_function: (Optional) If you want to use your own custom progress bar function
    :param show_progress: (Optional) Whether to show the built-in progress bar, defaults to False
    """

    if file_location is None:
        raise ValueError(f"'file_location' can not be None")

    file_location = Path(file_location)
    if not file_location.is_file():
        raise ValueError(f"File not found at {file_location}")
    if name is None:
        name = file_location.name

    if reply:
        timer = Timer()
        progress_bar_function = progress_bar_str

        async def progress_bar(downloaded_bytes, total_bytes):
            if timer.can_send():
                data = progress_bar_function(downloaded_bytes, total_bytes)
                await reply.edit(f"Uploading...\n{data}")

        with open(file_location, "rb") as f:
            the_file = await upload_file(
                client=client,
                file=f,
                name=name,
                progress_callback=progress_bar
            )
    elif progress_bar_function is None and show_progress:
        pbar = tqdm(
            total=file_location.stat().st_size,
            unit="B",
            unit_scale=True,
            dynamic_ncols=True,
            desc=description or name
        )

        async def terminal_progress(downloaded_bytes, _total_bytes):
            pbar.update(downloaded_bytes - pbar.n)

        with open(file_location, "rb") as f:
            the_file = await upload_file(
                client=client,
                file=f,
                name=name,
                progress_callback=terminal_progress
            )
        pbar.close()

    elif progress_bar_function is not None:
        with open(file_location, "rb") as f:
            the_file = await upload_file(
                client=client,
                file=f,
                name=name,
                progress_callback=progress_bar_function
            )

    else:
        with open(file_location, "rb") as f:
            the_file = await upload_file(
                client=client,
                file=f,
                name=name,
            )

    return the_file
