30. 출제의도 : 원의 성질과 코사인법칙을 이용하여 넓이를 함수로 나타내고 미분계수를 구할 수 있는가?

정답풀이 :
원의 중심을 $\mathrm{O}$라 하면 원의 반지름의 길이는 $5$이고 $\overline{\mathrm{OC}}=\overline{\mathrm{OA}}-\overline{\mathrm{AC}}=1$이다.
$\overline{\mathrm{CP}}=r(\theta)$라 하자.
선분 $\mathrm{PQ}$와 선분 $\mathrm{AB}$의 교점을 $\mathrm{H}$라 하면 $\mathrm{H}$는 선분 $\mathrm{PQ}$의 중점이고
$\overline{\mathrm{CH}}=r(\theta)\cos\theta,\quad \overline{\mathrm{PH}}=r(\theta)\sin\theta$
이므로
$S(\theta)=\dfrac{1}{2}\times\overline{\mathrm{PQ}}\times\overline{\mathrm{CH}}=\{r(\theta)\}^2\sin\theta\cos\theta=\dfrac{1}{2}\{r(\theta)\}^2\sin 2\theta$
이다.

$r(\theta)$를 구하기 위해 삼각형 $\mathrm{OCP}$에서 코사인법칙을 이용하자.
$\angle\mathrm{OCP}=\theta$, $\overline{\mathrm{OP}}=5$, $\overline{\mathrm{OC}}=1$이므로
$25=1+\{r(\theta)\}^2-2r(\theta)\cos\theta$
$\{r(\theta)\}^2-2r(\theta)\cos\theta-24=0$
$r(\theta)>0$이므로
$r(\theta)=\cos\theta+\sqrt{\cos^2\theta+24}$
이다.
$r'(\theta)=-\sin\theta-\dfrac{\sin\theta\cos\theta}{\sqrt{\cos^2\theta+24}}$

$S'(\theta)=r(\theta)r'(\theta)\sin 2\theta+\{r(\theta)\}^2\cos 2\theta$
이고 $\theta=\dfrac{\pi}{4}$일 때 $\sin 2\theta=1$, $\cos 2\theta=0$이므로
$S'\left(\dfrac{\pi}{4}\right)=r\left(\dfrac{\pi}{4}\right)r'\left(\dfrac{\pi}{4}\right)$
이다.
$\sqrt{\cos^2\dfrac{\pi}{4}+24}=\sqrt{\dfrac{49}{2}}=\dfrac{7}{\sqrt{2}}$이므로
$r\left(\dfrac{\pi}{4}\right)=\dfrac{1}{\sqrt{2}}+\dfrac{7}{\sqrt{2}}=4\sqrt{2}$
$r'\left(\dfrac{\pi}{4}\right)=-\dfrac{1}{\sqrt{2}}-\dfrac{\dfrac{1}{2}}{\dfrac{7}{\sqrt{2}}}=-\dfrac{\sqrt{2}}{2}-\dfrac{\sqrt{2}}{14}=-\dfrac{4\sqrt{2}}{7}$
이때 $r\left(\dfrac{\pi}{4}\right)=4\sqrt{2}$이면 점 $\mathrm{P}$의 위치는 $\overline{\mathrm{CH}}=4$, $\overline{\mathrm{OH}}=3$, $\overline{\mathrm{PH}}=4$이므로 $\overline{\mathrm{OP}}=5$를 만족시킨다.
$S'\left(\dfrac{\pi}{4}\right)=4\sqrt{2}\times\left(-\dfrac{4\sqrt{2}}{7}\right)=-\dfrac{32}{7}$
따라서
$-7\times S'\left(\dfrac{\pi}{4}\right)=32$

정답 32
