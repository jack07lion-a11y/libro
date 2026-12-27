"""G'uncha paketi (Drive'dan) qayerda ochilgan bo'lsa, GUNCHA_CODE shu papkani ko'rsatadi"""
import os,sys
CODE=os.environ.get('GUNCHA_CODE','/tmp/claude-0/s/885913855134/scratchpad/pkg/ghuncha/code');sys.path.insert(0,CODE)
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(CODE);WORK=os.environ.get('GUNCHA_WORK','/tmp/claude-0/s/885913855134/scratchpad/work');os.makedirs(WORK,exist_ok=True)
