from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from pathlib import Path
p=Path('assets/font')
for f,cl in [('cinzel-Cinzelwght',[(600,'Cinzel-SemiBold')]),('cormorantgaramond-CormorantGaramondwght',[(700,'Cormorant-Bold')]),('cormorantgaramond-CormorantGaramond-Italicwght',[(600,'Cormorant-Italic')]),('jost-Jostwght',[(500,'Jost-Medium'),(700,'Jost-Bold')])]:
 for w,tag in cl:
  font=TTFont(p/(f+'.ttf'))
  font=instantiateVariableFont(font,{'wght':w},optimize=True)
  font.save(p/(tag+'.ttf'))