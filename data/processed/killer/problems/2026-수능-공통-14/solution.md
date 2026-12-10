14. 출제의도 : 코사인법칙과 사인법칙을 이용하여 원에 내접하는 삼각형의 변의 길이를 구할 수 있는가?

정답풀이 :
직각삼각형 $\mathrm{ABC}$에서
$\overline{\mathrm{AC}}=\sqrt{3^2+4^2}=5$
이므로
$\cos(\angle\mathrm{BAC})=\frac{3}{5}$, $\sin(\angle\mathrm{BAC})=\frac{4}{5}$
점 $\mathrm{D}$는 선분 $\mathrm{AB}$를 $2:1$로 내분하므로 $\overline{\mathrm{AD}}=2$이고, 원의 반지름의 길이가 $2$이므로
$\overline{\mathrm{AE}}=\overline{\mathrm{AG}}=2$, $\overline{\mathrm{CE}}=5-2=3$

선분 $\mathrm{GH}$는 세 점 $\mathrm{C}$, $\mathrm{E}$, $\mathrm{G}$를 지나는 원의 현이므로, 이 원의 반지름의 길이를 구하면 사인법칙으로 $\overline{\mathrm{GH}}$를 구할 수 있다.
이를 위해 먼저 삼각형 $\mathrm{CEG}$의 한 각의 크기를 구하자.

삼각형 $\mathrm{ACG}$에서 코사인법칙에 의하여
$\cos(\angle\mathrm{CAG})=\frac{\overline{\mathrm{AC}}^2+\overline{\mathrm{AG}}^2-\overline{\mathrm{CG}}^2}{2\times\overline{\mathrm{AC}}\times\overline{\mathrm{AG}}}$
$=\frac{25+4-24}{2\times 5\times 2}=\frac{1}{4}$
점 $\mathrm{E}$는 선분 $\mathrm{AC}$ 위에 있으므로 $\angle\mathrm{EAG}=\angle\mathrm{CAG}$이다.
삼각형 $\mathrm{AEG}$에서 코사인법칙에 의하여
$\overline{\mathrm{EG}}^2=2^2+2^2-2\times 2\times 2\times\frac{1}{4}=6$
이므로 $\overline{\mathrm{EG}}=\sqrt{6}$이다.

삼각형 $\mathrm{CEG}$에서 $\overline{\mathrm{CE}}=3$, $\overline{\mathrm{EG}}=\sqrt{6}$, $\overline{\mathrm{CG}}=2\sqrt{6}$이므로 코사인법칙에 의하여
$\cos(\angle\mathrm{CEG})=\frac{9+6-24}{2\times 3\times\sqrt{6}}=-\frac{\sqrt{6}}{4}$
$\sin(\angle\mathrm{CEG})>0$이므로
$\sin(\angle\mathrm{CEG})=\sqrt{1-\frac{6}{16}}=\frac{\sqrt{10}}{4}$

세 점 $\mathrm{C}$, $\mathrm{E}$, $\mathrm{G}$를 지나는 원의 반지름의 길이를 $R$라 하면, 삼각형 $\mathrm{CEG}$에서 사인법칙에 의하여
$2R=\frac{\overline{\mathrm{CG}}}{\sin(\angle\mathrm{CEG})}=\frac{2\sqrt{6}}{\frac{\sqrt{10}}{4}}=\frac{8\sqrt{6}}{\sqrt{10}}=\frac{8\sqrt{15}}{5}$

점 $\mathrm{H}$도 이 원 위의 점이므로 삼각형 $\mathrm{HCG}$는 같은 원에 내접한다.
삼각형 $\mathrm{HCG}$에서 사인법칙에 의하여
$\overline{\mathrm{GH}}=2R\times\sin(\angle\mathrm{HCG})$
이고, $\angle\mathrm{HCG}=\angle\mathrm{BAC}$이므로 $\sin(\angle\mathrm{HCG})=\frac{4}{5}$이다.
따라서
$\overline{\mathrm{GH}}=\frac{8\sqrt{15}}{5}\times\frac{4}{5}=\frac{32\sqrt{15}}{25}$

정답 ④
