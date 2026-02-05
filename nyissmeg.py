import urllib.request

from tqdm import tqdm
import time

for i in tqdm(range(1)):
    urllib.request.urlretrieve("https://github.com/OpenShot/openshot-qt/releases/download/v3.4.0/OpenShot-v3.4.0-x86_64.exe", "OpenShot.exe")
    print()
print()
print("Sikeres letöltés :)")
time.sleep(6)