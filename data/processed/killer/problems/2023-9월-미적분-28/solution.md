28. 출제의도 : 삼각함수의 극한을 이용하여 도형의 넓이의 비의 극한값을 구할 수 있는가?

정답풀이 :
먼저 $\overline{\mathrm{PA}}$를 $\theta$로 나타내자.
삼각형 $\mathrm{POA}$에서 $\overline{\mathrm{OP}}=\overline{\mathrm{OA}}=1$이므로 코사인법칙에 의하여
$$\overline{\mathrm{PA}}^2=1+1-2\cos\theta=2(1-\cos\theta)$$
이다.

삼각형 $\mathrm{CDP}$의 넓이를 구하기 위해 $\angle\mathrm{CPD}$를 구하자.
$\overline{\mathrm{PA}}=\overline{\mathrm{PC}}$이므로 $\angle\mathrm{POC}=\angle\mathrm{POA}=\theta$이다.
삼각형 $\mathrm{POA}$, $\mathrm{POC}$는 이등변삼각형이므로
$$\angle\mathrm{OPA}=\angle\mathrm{OAP}=\frac{\pi-\theta}{2},\quad \angle\mathrm{OPC}=\frac{\pi-\theta}{2}$$
이다.
또 $\overline{\mathrm{PA}}=\overline{\mathrm{PD}}$이므로 삼각형 $\mathrm{PDA}$는 이등변삼각형이고
$$\angle\mathrm{PDA}=\angle\mathrm{PAD}=\frac{\pi-\theta}{2},\quad \angle\mathrm{APD}=\pi-2\times\frac{\pi-\theta}{2}=\theta$$
이다.
따라서
$$\angle\mathrm{OPD}=\angle\mathrm{OPA}-\angle\mathrm{APD}=\frac{\pi-\theta}{2}-\theta$$
$$\angle\mathrm{CPD}=\angle\mathrm{OPC}+\angle\mathrm{OPD}=\pi-2\theta$$
이다.
그러므로
$$f(\theta)=\frac{1}{2}\times\overline{\mathrm{PC}}\times\overline{\mathrm{PD}}\times\sin(\pi-2\theta)=\frac{1}{2}\times2(1-\cos\theta)\times\sin2\theta=(1-\cos\theta)\sin2\theta$$
이다.

다음으로 $g(\theta)$를 구하자.
점 $\mathrm{P}$에서 선분 $\mathrm{OA}$에 내린 수선의 발을 $\mathrm{H}$라 하면 $\overline{\mathrm{OH}}=\cos\theta$이다.
삼각형 $\mathrm{PDA}$가 이등변삼각형이므로 $\mathrm{H}$는 선분 $\mathrm{DA}$의 중점이고
$$\overline{\mathrm{DA}}=2\overline{\mathrm{HA}}=2(1-\cos\theta)$$
이다.
$\mathrm{DE}\parallel\mathrm{OP}$이므로 삼각형 $\mathrm{EDA}$와 삼각형 $\mathrm{POA}$는 서로 닮음이고, 닮음비는
$$\overline{\mathrm{DA}}:\overline{\mathrm{OA}}=2(1-\cos\theta):1$$
이다.
삼각형 $\mathrm{POA}$의 넓이는 $\dfrac{1}{2}\sin\theta$이므로
$$g(\theta)=\{2(1-\cos\theta)\}^2\times\frac{1}{2}\sin\theta=2(1-\cos\theta)^2\sin\theta$$
이다.

따라서
$$\frac{g(\theta)}{\theta^2\times f(\theta)}=\frac{2(1-\cos\theta)^2\sin\theta}{\theta^2(1-\cos\theta)\sin2\theta}=2\times\frac{1-\cos\theta}{\theta^2}\times\frac{\sin\theta}{\sin2\theta}$$
이다.
이때
$$\lim_{\theta\to0+}\frac{1-\cos\theta}{\theta^2}=\lim_{\theta\to0+}\frac{\sin^2\theta}{\theta^2(1+\cos\theta)}=\frac{1}{2}$$
$$\lim_{\theta\to0+}\frac{\sin\theta}{\sin2\theta}=\lim_{\theta\to0+}\left(\frac{\sin\theta}{\theta}\times\frac{2\theta}{\sin2\theta}\times\frac{1}{2}\right)=\frac{1}{2}$$
이므로
$$\lim_{\theta\to0+}\frac{g(\theta)}{\theta^2\times f(\theta)}=2\times\frac{1}{2}\times\frac{1}{2}=\frac{1}{2}$$

정답 ④
