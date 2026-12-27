# st.sh W H spp "frames1" "frames2": two workers, stills, then contact sheet a.png
cd /home/user/libro/films/sado; O=/home/user/libro/cache/sado/st; rm -rf $O; mkdir -p $O
for s in "$4" "$5"; do [ -n "$s" ] && (python3 render.py $O $1 $2 $3 "$s" 4 2>&1 | grep -E "FRAME|Error:|line [0-9]+, in" | cut -c1-200) & done; wait
cd $O; n=$(ls *.png | wc -l); ffmpeg -v error -y -pattern_type glob -i '*.png' -vf "scale=640:-1,tile=${6:-3}x$(( (n + ${6:-3} - 1) / ${6:-3} ))" -frames:v 1 ../a.png
