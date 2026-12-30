#!/bin/sh
# APK yig'ish.  SDK=<build-tools va platforma papkasi> KS=<kalit fayli> KSPASS=<parol> sh build.sh <chiqadigan.apk>
# SDK: dl.google.com/android/repository/ dan build-tools_r35.0.1_linux.zip va platform-35_r02.zip (ochilgan).
set -e
D=$(cd "$(dirname "$0")" && pwd); OUT=$(realpath -m "$1"); T=$(mktemp -d)
BT=$SDK/android-15; JAR=$SDK/android-35/android.jar
mkdir -p $T/assets/web $T/obj $T/dex
cp -r $D/../borono1/web/. $T/assets/web/
cp $D/font/inter800.ttf $T/assets/web/
# shrift internetdan emas, ilova ichidan
sed -i "s#<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com[^>]*>#<style>@font-face{font-family:Inter;font-weight:800;src:url(inter800.ttf)}</style>#" $T/assets/web/index.html
! grep -q googleapis $T/assets/web/index.html
javac -nowarn --release 8 -classpath $JAR -d $T/obj $D/src/*.java
$BT/d8 --release --min-api 24 --lib $JAR --output $T/dex $(find $T/obj -name '*.class')
$BT/aapt2 compile --dir $D/res -o $T/res.zip
$BT/aapt2 link -I $JAR --manifest $D/AndroidManifest.xml -o $T/a.apk $T/res.zip
(cd $T/dex && zip -q $T/a.apk classes.dex)
(cd $T && zip -q -r -0 a.apk assets)     # siqilmaydi: server to'g'ridan-to'g'ri o'qiydi
$BT/zipalign -f -p 4 $T/a.apk $T/b.apk
$BT/apksigner sign --ks "$KS" --ks-pass env:KSPASS --key-pass env:KSPASS --out "$OUT" $T/b.apk
rm -f "$OUT.idsig"; $BT/apksigner verify "$OUT"; rm -rf $T
ls -l "$OUT"
