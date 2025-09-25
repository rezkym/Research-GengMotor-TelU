#!/usr/bin/env python3
import urllib.request, urllib.error
from onvif import ONVIFCamera
from zeep.exceptions import Fault

IP = "192.168.0.41"
PORTS = [80, 8000, 8080, 8899, 81]   # tambah/ubah kalau perlu
USERS = ["admin"]
PASSWORDS = ["", "admin", "admin123", "123456"]

def http_status(ip, port):
    url = f"http://{ip}:{port}/onvif/device_service"
    try:
        with urllib.request.urlopen(url, timeout=2) as r:
            return r.getcode()
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return None

def try_onvif(ip, port, user, pw):
    try:
        cam = ONVIFCamera(ip, port, user, pw, no_cache=True)
        dev = cam.create_devicemgmt_service()
        info = dev.GetDeviceInformation()
        media = cam.create_media_service()
        profiles = media.GetProfiles()
        uris = []
        for pr in profiles:
            uri = media.GetStreamUri({
                'StreamSetup': {'Stream': 'RTP-Unicast','Transport': {'Protocol': 'RTSP'}},
                'ProfileToken': pr.token
            }).Uri
            uris.append((getattr(pr, "Name", pr.token), uri))
        return True, info, uris
    except Fault as e:
        return False, f"SOAP Fault: {e}", None
    except Exception as e:
        return False, str(e), None

def main():
    print(f"== Quick HTTP check for /onvif/device_service on {IP}")
    for p in PORTS:
        s = http_status(IP, p)
        print(f" Port {p}: {s}")

    print("\n== Trying ONVIF logins")
    for p in PORTS:
        for u in USERS:
            for pw in PASSWORDS:
                ok, info, uris = try_onvif(IP, p, u, pw)
                mark = "✅" if ok else "❌"
                pw_label = pw if pw else "(empty)"
                print(f"{mark} port={p} user={u} pass={pw_label}")
                if ok:
                    print(f"   Device: {info.Manufacturer} {info.Model} (FW {info.FirmwareVersion})")
                    for name, uri in uris:
                        print(f"   Profile: {name} → {uri}")
                    print("\n-- FIRST WORKING COMBINATION FOUND --")
                    return
    print("\nTidak ada kombinasi yang berhasil. Coba aktifkan ONVIF/RTSP di kamera, atau cek lagi portnya.")

if __name__ == "__main__":
    main()
