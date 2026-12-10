13. 출제의도 : 코사인법칙과 사인법칙을 이용하여 삼각형의 외접원의 반지름의 길이에 대한 값을 구할 수 있는가?

정답풀이 :
먼저 삼각형 ABC에서 $\overline{\mathrm{AC}}$를 구하여 $S_1$을 계산하자.
$\overline{\mathrm{AC}}=x$ $(x>0)$라 하면 삼각형 ABC에서 코사인법칙에 의하여
$\overline{\mathrm{BC}}^2=\overline{\mathrm{AB}}^2+\overline{\mathrm{AC}}^2-2\times\overline{\mathrm{AB}}\times\overline{\mathrm{AC}}\times\cos\dfrac{\pi}{3}$
$13=9+x^2-3x$
$x^2-3x-4=0$
$(x-4)(x+1)=0$
$x>0$이므로 $x=4$, 즉 $\overline{\mathrm{AC}}=4$이다.
따라서
$S_1=\dfrac12\times3\times4\times\sin\dfrac{\pi}{3}=3\sqrt3$

$\angle\mathrm{ADC}=\theta$라 하면 삼각형 ACD의 넓이는
$S_2=\dfrac12\times\overline{\mathrm{AD}}\times\overline{\mathrm{CD}}\times\sin\theta=\dfrac92\sin\theta$
$S_2=\dfrac56S_1=\dfrac{5\sqrt3}{2}$이므로
$\dfrac92\sin\theta=\dfrac{5\sqrt3}{2}$, 즉 $\sin\theta=\dfrac{5\sqrt3}{9}$

이때 이러한 사각형이 존재하는지 확인하자.
$\cos\theta=\pm\sqrt{1-\dfrac{75}{81}}=\pm\dfrac{\sqrt6}{9}$이고, 삼각형 ACD에서 코사인법칙에 의하여
$\overline{\mathrm{AD}}^2+\overline{\mathrm{CD}}^2=16+18\cos\theta$
이다. 산술평균과 기하평균의 관계에 의하여 $\overline{\mathrm{AD}}^2+\overline{\mathrm{CD}}^2\ge2\times9=18$이어야 하므로 $\cos\theta>0$, 즉 $\cos\theta=\dfrac{\sqrt6}{9}$이고 이때 $16+2\sqrt6\ge18$을 만족시킨다.

삼각형 ACD에서 사인법칙에 의하여
$\dfrac{\overline{\mathrm{AC}}}{\sin\theta}=2R$, 즉 $R=\dfrac{4}{2\sin\theta}=\dfrac{2}{\sin\theta}$
따라서
$\dfrac{R}{\sin(\angle\mathrm{ADC})}=\dfrac{2}{\sin^2\theta}$
$\qquad\qquad\qquad=\dfrac{2}{\dfrac{75}{81}}=\dfrac{54}{25}$

정답 ①
