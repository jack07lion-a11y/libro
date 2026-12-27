# post every still in st/ -> a.png
cd /home/user/libro/films/sado; O=../../cache/sado/st; rm -f $O/p_*; ls $O | grep -E '^[0-9]+.png' | sed 's/.png//' | xargs -P4 -I{} sh -c "python3 post.py $O still \$(echo {} | sed 's/^0*//') $O/p_{}.png 2>&1 | grep -E Error:"
n=$(ls $O/p_*.png | wc -l); ffmpeg -v error -y -pattern_type glob -i "$O/p_*.png" -vf "scale=${2:-960}:-1,tile=${1:-2}x$(( (n + ${1:-2} - 1) / ${1:-2} ))" -frames:v 1 ../../cache/sado/a.png
