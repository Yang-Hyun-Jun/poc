28. 출제의도 : 부채꼴의 넓이와 삼각함수의 극한을 이용하여 도형의 넓이에 대한 극한값을 구할 수 있는가?

정답풀이 :
먼저 필요한 길이와 각을 $\theta$로 나타내자.
선분 AB는 반원의 지름이므로 $\angle\mathrm{APB}=\frac{\pi}{2}$이고
$$\overline{\mathrm{AP}}=\overline{\mathrm{AB}}\cos\theta=2\cos\theta$$
이다.
점 O는 반원의 중심이므로 $\overline{\mathrm{OA}}=\overline{\mathrm{OP}}=1$이고, 원주각과 중심각의 관계에 의하여 $\angle\mathrm{POB}=2\theta$이다.
호 PR와 호 RB의 길이의 비가 $3:7$이므로
$$\angle\mathrm{ROB}=2\theta\times\frac{7}{10}=\frac{7}{5}\theta$$
이다.
직각삼각형 AHO에서 $\overline{\mathrm{OA}}=1$, $\angle\mathrm{OAH}=\theta$이므로
$$\overline{\mathrm{OH}}=\sin\theta,\quad \overline{\mathrm{AH}}=\cos\theta$$
이다.

다음으로 $S_1$, $S_2$를 직접 구하지 않고, 두 영역에 공통으로 붙어 있는 영역을 이용하여 $S_1-S_2$를 구하자.
[그림: 반원 위에 점 A를 중심으로 하고 반지름이 AP인 부채꼴 APQ를 그린다. 이 부채꼴은 선분 OH와 선분 OT에 의하여 삼각형 AHO, 영역 S1, 선분 OT·호 TQ·선분 QO로 둘러싸인 영역 U로 나뉜다. 또 점 O를 중심으로 하는 부채꼴 ORB는 영역 U와 영역 S2로 나뉜다.]
선분 OT, 호 TQ, 선분 QO로 둘러싸인 부분의 넓이를 $U$라 하자.
중심이 A이고 반지름의 길이가 $2\cos\theta$, 중심각의 크기가 $\theta$인 부채꼴 APQ는 삼각형 AHO, $S_1$, $U$로 나누어지므로
$$\frac{1}{2}(2\cos\theta)^2\theta=\frac{1}{2}\sin\theta\cos\theta+S_1+U \quad ⋯⋯ ㉠$$
이다.
중심이 O이고 반지름의 길이가 1, 중심각의 크기가 $\frac{7}{5}\theta$인 부채꼴 ORB는 $U$와 $S_2$로 나누어지므로
$$\frac{1}{2}\times 1^2\times\frac{7}{5}\theta=U+S_2 \quad ⋯⋯ ㉡$$
이다.
㉠$-$㉡을 하면
$$S_1-S_2=2\theta\cos^2\theta-\frac{1}{2}\sin\theta\cos\theta-\frac{7}{10}\theta$$
이다.

따라서
$$\frac{S_1-S_2}{\overline{\mathrm{OH}}}=\frac{2\theta\cos^2\theta}{\sin\theta}-\frac{1}{2}\cos\theta-\frac{7}{10}\times\frac{\theta}{\sin\theta}$$
이고, $\lim_{\theta\to 0+}\frac{\theta}{\sin\theta}=1$이므로
$$a=\lim_{\theta\to 0+}\frac{S_1-S_2}{\overline{\mathrm{OH}}}=2-\frac{1}{2}-\frac{7}{10}=\frac{4}{5}$$
이다.
그러므로
$$50a=50\times\frac{4}{5}=40$$

정답 40
