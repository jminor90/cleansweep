import os
import shutil

#Fill In Quotes the File Path to the Directory/Folder you want to target
#example: C:/Users/Your Name/Downloads
#the r infront of the quotes is for raw data - easy copy paste
folder_path = r""

#"Folder Name": [".FileTypes"]
file_types = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".svg"],
    "Data Files": [".bin", ".dat", ".key", ".log", ".mpp", ".obb"],
    "Audio": [".mp3", ".wav", ".aif", ".flac", ".m3u", ".m4a", ".mid", ".ogg", ".wma"],
    "Video": [".mp4", ".3gp", ".asf", ".avi", ".flv", ".m4v", ".mov", ".mpg", ".swf", ".ts", ".vob", ".wmv"],
    "PDFs": [".pdf"],
    "Email": [".eml"],
    "Applications": [".exe", ".apk", ".app", ".bat", ".cmd", ".ipa", ".jar", ".run", ".sh"],
    "Zip Files": [".zip", ".7z", ".pkg", ".zipx"],
    "Spreadsheets": [".csv",".xcl",".xlsx",".xls",".ods", ".numbers"],
    "JSON": [".json"],
    "Web Files": [".html", ".css", ".js", ".asp", ".aspx", ".cer", ".jsp", ".php", ".xhtml"],
    "Documents": [".txt", ".doc", ".docx", ".odt", ".rtf", ".wpd"],
    "PowerPoint": [".ppt", ".pptx"]
}

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    if os.path.isdir(file_path):
        continue

    ext = os.path.splitext(filename)[1].lower()
    for folder, extensions in file_types.items():
        if ext in extensions:
            target_folder = os.path.join(folder_path, folder)
            os.makedirs(target_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(target_folder, filename))
            break