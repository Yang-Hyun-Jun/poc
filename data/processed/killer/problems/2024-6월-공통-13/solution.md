13. 출제의도 : 사인법칙과 코사인법칙을 이용하여 사각형의 변의 길이의 합을 구할 수 있는가?

정답풀이 :
선분 $\mathrm{AE}$는 원의 지름이고 세 점 $\mathrm{A}$, $\mathrm{P_1}$, $\mathrm{P_2}$는 이 원 위에 있으므로 이 원은 삼각형 $\mathrm{AP_1P_2}$의 외접원이다.
이때 점 $\mathrm{P_1}$, $\mathrm{P_2}$는 각각 선분 $\mathrm{AB}$, $\mathrm{AD}$ 위의 점이므로 $\angle \mathrm{P_1AP_2}=\angle \mathrm{DAB}$이다.
삼각형 $\mathrm{AP_1P_2}$에서 사인법칙에 의하여
$$\overline{\mathrm{P_1P_2}}=\overline{\mathrm{AE}}\times\sin(\angle \mathrm{DAB})$$
같은 방법으로 삼각형 $\mathrm{CQ_1Q_2}$에서 사인법칙에 의하여
$$\overline{\mathrm{Q_1Q_2}}=\overline{\mathrm{CE}}\times\sin(\angle \mathrm{BCD})$$
이다.

$\cos(\angle \mathrm{BCD})=-\dfrac{1}{3}$이므로
$$\sin(\angle \mathrm{BCD})=\sqrt{1-\frac{1}{9}}=\frac{2\sqrt{2}}{3}$$
점 $\mathrm{E}$는 선분 $\mathrm{AC}$를 $1:2$로 내분하므로 $\overline{\mathrm{CE}}=2\overline{\mathrm{AE}}$이다.
$\overline{\mathrm{P_1P_2}}:\overline{\mathrm{Q_1Q_2}}=3:5\sqrt{2}$에서
$$\frac{\overline{\mathrm{AE}}\sin(\angle \mathrm{DAB})}{2\overline{\mathrm{AE}}\times\frac{2\sqrt{2}}{3}}=\frac{3}{5\sqrt{2}}$$
$$\sin(\angle \mathrm{DAB})=\frac{3}{5\sqrt{2}}\times\frac{4\sqrt{2}}{3}=\frac{4}{5}$$
$\angle \mathrm{DAB}>\dfrac{\pi}{2}$이므로
$$\cos(\angle \mathrm{DAB})=-\sqrt{1-\frac{16}{25}}=-\frac{3}{5}$$

삼각형 $\mathrm{ABD}$의 넓이가 $2$이므로
$$\frac{1}{2}\times\overline{\mathrm{AB}}\times\overline{\mathrm{AD}}\times\frac{4}{5}=2$$
$$\overline{\mathrm{AB}}\times\overline{\mathrm{AD}}=5 \quad\cdots\cdots ㉠$$
이제 선분 $\mathrm{BD}$의 길이를 두 삼각형에서 각각 나타내 보자.
삼각형 $\mathrm{BCD}$에서 코사인법칙에 의하여
$$\overline{\mathrm{BD}}^2=3^2+2^2-2\times3\times2\times\left(-\frac{1}{3}\right)=17$$
삼각형 $\mathrm{ABD}$에서 코사인법칙에 의하여
$$\overline{\mathrm{BD}}^2=\overline{\mathrm{AB}}^2+\overline{\mathrm{AD}}^2-2\times\overline{\mathrm{AB}}\times\overline{\mathrm{AD}}\times\left(-\frac{3}{5}\right)$$
㉠에 의하여
$$17=\overline{\mathrm{AB}}^2+\overline{\mathrm{AD}}^2+6$$
$$\overline{\mathrm{AB}}^2+\overline{\mathrm{AD}}^2=11$$
따라서
$$(\overline{\mathrm{AB}}+\overline{\mathrm{AD}})^2=\overline{\mathrm{AB}}^2+\overline{\mathrm{AD}}^2+2\times\overline{\mathrm{AB}}\times\overline{\mathrm{AD}}=11+10=21$$
이므로 $\overline{\mathrm{AB}}+\overline{\mathrm{AD}}=\sqrt{21}$이다.
이때 $\overline{\mathrm{AB}}$, $\overline{\mathrm{AD}}$는 이차방정식 $x^2-\sqrt{21}x+5=0$의 두 근이고, 판별식 $21-20>0$이므로 $\overline{\mathrm{AB}}>\overline{\mathrm{AD}}$인 두 양수가 존재한다.

정답 ①
