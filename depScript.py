import os
import urllib.request
import zipfile

bin_dir = os.path.join(os.getcwd(), 'bin')
if not os.path.exists(bin_dir):
    os.makedirs(bin_dir)

# إضافة أداة waybackurls للقائمة
tools = {
    "subfinder.exe": "https://github.com/projectdiscovery/subfinder/releases/download/v2.6.6/subfinder_2.6.6_windows_amd64.zip",
    "httpx.exe": "https://github.com/projectdiscovery/httpx/releases/download/v1.6.0/httpx_1.6.0_windows_amd64.zip",
    "waybackurls.exe": "https://github.com/tomnomnom/waybackurls/releases/download/v0.1.0/waybackurls-windows-amd64.zip"
}

def download_and_extract(tool_name, url):
    zip_path = os.path.join(bin_dir, "temp.zip")
    print(f"Downloading {tool_name}...")
    try:
        urllib.request.urlretrieve(url, zip_path)
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            for file in zip_ref.namelist():
                # فك ضغط أي ملف exe موجود جوه الزيب
                if file.endswith('.exe'):
                    zip_ref.extract(file, bin_dir)
                    print(f"Successfully extracted {file}")
                # ملاحظة: بعض الزيبات مفيهاش exe مباشرة، ممكن نحتاج نعيد تسمية الملف
        if os.path.exists(zip_path):
            os.remove(zip_path)
    except Exception as e:
        print(f"Error downloading {tool_name}: {e}")

for tool, link in tools.items():
    download_and_extract(tool, link)

print("\nDone! Now try running the scan again.")