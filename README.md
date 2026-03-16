# FastTelethon helper

- Make use of FastTelethon to upload and download files

## Usage:
</br>

## Installation:
  ```
  pip install FastTelethonhelper
  ```

### Downloads:
- Usage
  ```
  from FastTelethonhelper import fast_download
  ```
- When you need to download file, 
    ```
    downloaded_location = await fast_download(client, msg, reply, download_folder, filename, progress_bar_function)
    ```
    - `client` = Telegram Client(Required)
    - `msg` = The message object which has the file to be downloaded(Required)
    - `reply` = The message on which you want the progress bar. Basically you can use a telegram chat message as a progress bar(Optional)
    - `download_folder` = Location where you want file to be downloaded, defaults to ./downloads/ (Optional)
    - `filename` = The name you want to download the file as, defaults to attachment filename (Optional)
    - `progress_bar_function` = You can define a custom progress bar with tqdm(Optional)
    - `show_progress`= Whether to show the built-in progress bar, defaults to False (Optional)
    - `description` = Description of the built-in progress bar (Optional)
    <br>
  Note: if `reply`, `show_progress` and `progress_bar_function` are all passed in the argument. The priority goes like this <br>
  `reply`>`progress_bar_function`>`show_progress` 
  
</br>
- The function returns the download location as a string

</br>
</br>

### Uploads:
- Usage
  ```
  from FastTelethonhelper import fast_upload
  ```
- When you need to upload file, 
  ```
  await fast_upload(client, file_location, reply, name, progress_bar_function)
  ```
  - `client` = TelegramClient(Required)
  - `file_location` = Where the file is located(Required)
  - `reply` = The message on which you want the progress bar. Basically you can use a telegram chat message as a progress bar(Optional)
  - `name` = Name of the file you want while uploading(Optional)
  - `progress_bar_function` = You can define a custom progress bar with tqdm(Optional)
  - `show_progress`= Whether to show the built-in progress bar, defaults to False (Optional)
  - `description` = Description of the built-in progress bar (Optional)

   Note: if `reply`, `show_progress` and `progress_bar_function` are all passed in the argument. The priority goes like this <br>
  `reply`>`progress_bar_function`>`show_progress` 
- This function returns the file object which you can use in send_message in telethon example 
  ``` 
  await bot.send_message(file=<what this function returns>)
  ```
</br>
</br>

# Credits
- [MiyukiKun](https://github.com/MiyukiKun) for getting this together
- [Loonami](https://github.com/LonamiWebs) for [telethon](https://github.com/LonamiWebs/Telethon)
- [Tulir Asokan](https://github.com/tulir) for [mautrix-telegram](https://github.com/tulir/mautrix-telegram)
