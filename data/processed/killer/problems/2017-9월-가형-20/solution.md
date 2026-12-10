20. 출제의도 : 원의 성질과 삼각함수의 극한을 이용하여 도형의 길이에 대한 극한값을 구할 수 있는가?

정답풀이 :
[그림: 정사각형 ABCD에서 변 CD 위의 점 E, 선분 DE를 지름으로 하는 원(중심 O는 선분 DE의 중점), 직선 BE의 연장선 위의 점 F, 선분 DF와 그 중점 N, 호 DF의 이등분점 M. 점 O에서 선분 DF에 내린 수선이 N을 지나 M에 이른다.]
선분 DE의 중점을 O, 선분 DF의 중점을 N, 점 E를 포함하지 않는 호 DF를 이등분하는 점을 M이라 하자.
삼각형 BCE에서 $\overline{\mathrm{BC}}=1$, $\angle\mathrm{EBC}=\theta$이므로 $\overline{\mathrm{CE}}=\tan\theta$이고
$$\overline{\mathrm{DE}}=1-\tan\theta$$
이다.
선분 DE는 원의 지름이므로 $\angle\mathrm{DFE}=\dfrac{\pi}{2}$이다.
또 $\angle\mathrm{BEC}=\dfrac{\pi}{2}-\theta$이고 $\angle\mathrm{DEF}$와 $\angle\mathrm{BEC}$는 맞꼭지각이므로 $\angle\mathrm{DEF}=\dfrac{\pi}{2}-\theta$이다.
직각삼각형 DFE에서
$$\overline{\mathrm{EF}}=\overline{\mathrm{DE}}\cos\left(\frac{\pi}{2}-\theta\right)=\overline{\mathrm{DE}}\sin\theta$$
이다.
원의 중심 O에서 현 DF에 내린 수선은 현 DF를 이등분하므로 N을 지나고, 그 연장선은 호 DF를 이등분하므로 M을 지난다.
즉, 세 점 O, N, M은 한 직선 위에 있고
$$\overline{\mathrm{MN}}=\overline{\mathrm{OM}}-\overline{\mathrm{ON}}$$
이다.
$\overline{\mathrm{OM}}=\dfrac{1}{2}\overline{\mathrm{DE}}$이고, 삼각형 DFE에서 O, N은 각각 선분 DE, DF의 중점이므로
$$\overline{\mathrm{ON}}=\frac{1}{2}\overline{\mathrm{EF}}=\frac{1}{2}\overline{\mathrm{DE}}\sin\theta$$
이다.
선분 MN이 지름이므로
$$r(\theta)=\frac{1}{2}\overline{\mathrm{MN}}=\frac{1}{4}\overline{\mathrm{DE}}(1-\sin\theta)=\frac{1}{4}(1-\tan\theta)(1-\sin\theta)$$
이다.
$\theta\to\dfrac{\pi}{4}-$일 때 $1-\tan\theta\to0$이므로 $\dfrac{1-\tan\theta}{\frac{\pi}{4}-\theta}$의 극한을 구하자.
$\dfrac{\pi}{4}-\theta=t$라 하면 $\theta\to\dfrac{\pi}{4}-$일 때 $t\to0+$이고
$$\tan\theta=\tan\left(\frac{\pi}{4}-t\right)=\frac{1-\tan t}{1+\tan t}$$
이므로
$$1-\tan\theta=\frac{2\tan t}{1+\tan t}$$
이다.
따라서
$$\lim_{\theta\to\frac{\pi}{4}-}\frac{1-\tan\theta}{\frac{\pi}{4}-\theta}=\lim_{t\to0+}\frac{\tan t}{t}\times\frac{2}{1+\tan t}=1\times2=2$$
이다.
그러므로
$$\lim_{\theta\to\frac{\pi}{4}-}\frac{r(\theta)}{\frac{\pi}{4}-\theta}=\frac{1}{4}\times2\times\left(1-\frac{\sqrt{2}}{2}\right)=\frac{1}{4}(2-\sqrt{2})$$

정답 ④
