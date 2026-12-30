#!/bin/bash
# APK yig'ish. SDK=<papka> ichida android-15/ (build-tools 35) va android-35/ (platforma) bo'lsin,
# zip'lar: https://dl.google.com/android/repository/{build-tools_r35.0.1_linux,platform-35_r02}.zip
set -e
cd "$(dirname "$0")"
: "${SDK:?SDK papkasini bering}"
BT=$(dirname "$(find "$SDK" -name aapt2 -type f | head -1)")
JAR=$(find "$SDK" -name android.jar | head -1)
rm -rf out && mkdir -p out/classes out/dex
"$BT/aapt2" compile --dir res -o out/res.zip
"$BT/aapt2" link -o out/unsigned.apk -I "$JAR" --manifest AndroidManifest.xml out/res.zip
javac -nowarn --release 11 -classpath "$JAR" -d out/classes src/uz/inqilob/*.java
"$BT/d8" --min-api 26 --lib "$JAR" --output out/dex $(find out/classes -name '*.class')
(cd out/dex && zip -q ../unsigned.apk classes.dex)
"$BT/zipalign" -f 4 out/unsigned.apk out/aligned.apk
KS="${KEYSTORE:-$SDK/inqilob.keystore}"   # kalit repoga qo'yilmaydi
[ -f "$KS" ] || keytool -genkeypair -keystore "$KS" -storepass inqilob -keypass inqilob -alias k \
  -keyalg RSA -keysize 2048 -validity 10000 -dname CN=Inqilob
"$BT/apksigner" sign --ks "$KS" --ks-pass pass:inqilob --out out/inqilob.apk out/aligned.apk
"$BT/apksigner" verify out/inqilob.apk
ls -l out/inqilob.apk
