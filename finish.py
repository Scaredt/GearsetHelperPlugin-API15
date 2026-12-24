import json, pathlib
fork = "https://github.com/Scaredt/GearsetHelperPlugin"
up = "https://github.com/KhloeLeclair/GearsetHelperPlugin"
rawup = "https://raw.githubusercontent.com/KhloeLeclair/GearsetHelperPlugin/"
raw = "https://raw.githubusercontent.com/Scaredt/GearsetHelperPlugin/"

p = pathlib.Path("GearsetHelperPlugin/GearsetHelperPlugin.json")
m = json.loads(p.read_text(encoding="utf-8-sig"))
m["RepoUrl"] = fork
m["IconUrl"] = raw + "main/images/icon.png"
m["ImageUrls"] = [u.replace(rawup, raw) for u in m["ImageUrls"]]
p.write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8", newline="\n")

zipurl = fork + "/releases/download/v2.7.0.0/latest.zip"
entry = dict(m, AssemblyVersion="2.7.0.0", DalamudApiLevel=15,
             DownloadLinkInstall=zipurl, DownloadLinkUpdate=zipurl, DownloadLinkTesting=zipurl)
pathlib.Path("repo.json").write_text(json.dumps([entry], indent=2) + "\n", encoding="utf-8", newline="\n")
pathlib.Path("testing-repo.json").unlink()

r = pathlib.Path("README.md")
note = f"""> **Unofficial update for Dalamud API 15.** This fork of [Khloe Leclair's Gearset Helper]({up}) (MIT) is not supported by the original author.
>
> To install, open `/xlsettings` > Experimental > Custom Plugin Repositories, add the address below, save, then find Gearset Helper in `/xlplugins`.
>
> `{raw}main/repo.json`

"""
r.write_text(note + r.read_text(encoding="utf-8-sig"), encoding="utf-8")
