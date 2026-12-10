30. 출제의도 : 탄젠트함수의 덧셈정리와 함수의 극한을 이용하여 교점의 좌표로 정의된 수열의 극한값을 구할 수 있는가?

정답풀이 :
두 그래프의 교점의 위치를 먼저 살펴보자.
$x\ge0$에서 $\frac{\sqrt{x}}{10}\ge0$이므로 교점에서 $\tan x\ge0$이다.
자연수 $m$에 대하여 구간 $\left(m\pi-\frac{\pi}{2}, m\pi+\frac{\pi}{2}\right)$에서 $\tan x$는 $-\infty$에서 $\infty$까지 증가하고 $\frac{\sqrt{x}}{10}$의 증가는 이보다 느리므로, 이 구간에서 교점은 구간 $\left(m\pi, m\pi+\frac{\pi}{2}\right)$에 하나씩 있다.
또 구간 $\left[0, \frac{\pi}{2}\right)$에서는 $x=0$과 또 하나의 교점이 있다.
따라서 충분히 큰 $n$에 대하여 $a_n$과 $a_{n+1}$은 이웃한 두 구간에 하나씩 있으므로
$$a_n=m\pi+\frac{\pi}{2}-\theta_n \quad \left(0<\theta_n<\frac{\pi}{2}\right)$$
라 하면 $a_{n+1}=(m+1)\pi+\frac{\pi}{2}-\theta_{n+1}$이다.
$\tan a_n=\tan\left(\frac{\pi}{2}-\theta_n\right)=\frac{1}{\tan\theta_n}$이므로
$$\tan\theta_n=\frac{10}{\sqrt{a_n}}$$
이고, $\lim_{n\to\infty}a_n=\infty$이므로 $\lim_{n\to\infty}\theta_n=0$이다.

$a_{n+1}-a_n=\pi+\theta_n-\theta_{n+1}$이므로 $\tan(a_{n+1}-a_n)=\tan(\theta_n-\theta_{n+1})$이고, 탄젠트함수의 덧셈정리에 의하여
$$\tan(\theta_n-\theta_{n+1})=\frac{\tan\theta_n-\tan\theta_{n+1}}{1+\tan\theta_n\tan\theta_{n+1}}=\frac{\frac{10}{\sqrt{a_n}}-\frac{10}{\sqrt{a_{n+1}}}}{1+\frac{100}{\sqrt{a_na_{n+1}}}}$$
$$=\frac{10(\sqrt{a_{n+1}}-\sqrt{a_n})}{\sqrt{a_na_{n+1}}+100}=\frac{10(a_{n+1}-a_n)}{(\sqrt{a_na_{n+1}}+100)(\sqrt{a_{n+1}}+\sqrt{a_n})}$$
그러므로
$$a_n^{\frac{3}{2}}\tan(a_{n+1}-a_n)=\frac{10(a_{n+1}-a_n)}{\left(\sqrt{\frac{a_{n+1}}{a_n}}+\frac{100}{a_n}\right)\left(\sqrt{\frac{a_{n+1}}{a_n}}+1\right)}$$
이때 $\lim_{n\to\infty}(a_{n+1}-a_n)=\lim_{n\to\infty}(\pi+\theta_n-\theta_{n+1})=\pi$이고, $\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\lim_{n\to\infty}\left(1+\frac{a_{n+1}-a_n}{a_n}\right)=1$이므로
$$\lim_{n\to\infty}a_n^{\frac{3}{2}}\tan(a_{n+1}-a_n)=\frac{10\pi}{(1+0)\times(1+1)}=5\pi$$
따라서
$$\frac{1}{\pi^2}\times\lim_{n\to\infty}a_n^3\tan^2(a_{n+1}-a_n)=\frac{1}{\pi^2}\times(5\pi)^2=25$$

정답 25
