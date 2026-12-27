#!/usr/bin/env bash
# Needs: JDK, apktool.jar (2.10.0), aapt2, zipalign, apksigner, dalvik-exchange, python3-pil
# Usage: ANDROID_JAR=/path/android.jar KEYSTORE=/path/key.jks ./build.sh
set -e
curl -fL -o pojav.apk https://github.com/PojavLauncherTeam/PojavLauncher/releases/download/gladiolus/PojavLauncher.apk
java -jar apktool.jar d -f -s pojav.apk -o d
python3 rebrand.py
python3 redesign.py
mkdir -p ui/obj
javac --release 8 -cp "$ANDROID_JAR" -d ui/obj ui/src/ThemeBar.java
dalvik-exchange --dex --min-sdk-version=21 --output=d/classes16.dex ui/obj
python3 home.py
java -jar apktool.jar b d -o unsigned.apk
zipalign -p -f 4 unsigned.apk aligned.apk
apksigner sign --ks "$KEYSTORE" --out PechLauncher.apk aligned.apk
